"""Prove the finished videos match the source clips, and list clips that were never used.

python3 check.py project.json [folder-of-all-client-clips]
Exits with an error if a shot's colour, brightness or contrast moved, or if a clip was left out.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

import phone
import ugc

LIMIT = 3.0  # out of 255, against the source clip put through the phone's own conversion


def frames(path, t, vf, n=1):
    b = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-ss", f"{max(t, 0):.4f}", "-i", str(path),
                        "-frames:v", str(n), "-vf", vf + "format=yuv444p16le", "-f", "rawvideo", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint16).reshape(-1, 3, ugc.H, ugc.W)[:, :, ::8, ::8].astype(float) / 256


def rgb(a, kr, kb):
    y, b, r = (a[0] - 16) / 219, (a[1] - 128) / 224, (a[2] - 128) / 224
    red, blue = y + 2 * (1 - kr) * r, y + 2 * (1 - kb) * b
    return np.stack([red, (y - kr * red - kb * blue) / (1 - kr - kb), blue], -1)


def main():
    pf = Path(sys.argv[1]).resolve()
    p, base = json.loads(pf.read_text()), pf.parent
    if p.get("colour") != "original":
        raise SystemExit("Only checks projects with \"colour\": \"original\".")
    keep, speed = p["voiceover"]["keep"], p["voiceover"].get("speed", 1)
    starts = [round(ugc.out_time(t, keep, speed) * ugc.FPS) / ugc.FPS for t in p["cuts"]]
    jobs = [(n, i, s) for n, v in p["videos"].items() for i, s in enumerate(v)]

    def one(job):
        name, i, s = job
        src = base / p["clips"][s[0]]["file"]
        vf = ugc.crop({"info": ugc.probe(src)}, *s[2:5])[0].split(",", 1)[1]
        a = rgb(frames(base / p.get("output", "out") / f"{name}.mp4", starts[i] + .001, "")[0], .2126, .0722)
        r = [phone.convert(rgb(f, .2627, .0593)) for f in frames(src, s[1] - .04, vf, 6)]
        d = min((a - f for f in r), key=lambda d: np.abs(d).mean())  # nearest source frame
        return name, i + 1, s[0], np.abs(d.mean((0, 1))).max() * 255

    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(one, jobs))
    bad = [r for r in res if r[3] > LIMIT]
    print(f"{len(res)} shots, biggest change {max(r[3] for r in res):.2f} of 255")
    for r in bad:
        print("COLOUR CHANGED: %s shot %d (%s) by %.1f" % r)
    sent = sorted({str(base / p.get("output", "out") / f"{n}.mp4") for n, _, _ in jobs})
    gate = subprocess.run([sys.executable, str(Path(__file__).with_name("gate.py")), *sent]).returncode
    missed = []
    if len(sys.argv) > 2:
        used = {Path(p["clips"][s[0]]["file"]).stem for _, _, s in jobs}
        missed = sorted(f.name for f in Path(sys.argv[2]).iterdir()
                        if f.suffix.lower() in (".mov", ".mp4") and f.stem not in used)
        for f in missed:
            print("NOT USED:", f)
    sys.exit(bool(bad or missed or gate))


if __name__ == "__main__":
    main()
