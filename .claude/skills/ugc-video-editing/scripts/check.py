"""Prove the finished videos match the source clips, and list clips that were never used.

python3 check.py project.json [folder-of-all-client-clips]
Exits with an error if a shot's colour, brightness or contrast moved, or if a clip was left out.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import ugc

LIMIT = 2.0  # out of 1023. Untouched shots measure under 1.


def frames(path, t, vf, n=1):
    b = subprocess.run(["ffmpeg", "-v", "error", "-threads", "1", "-ss", f"{max(t, 0):.4f}", "-i", str(path),
                        "-frames:v", str(n), "-vf", vf + "scale=108:192:flags=area,format=yuv444p10le",
                        "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint16).reshape(-1, 3, 192 * 108).astype(float)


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
        vf = ugc.crop({"info": ugc.probe(src)}, *s[2:5])[0].split(",", 1)[1].split("scale")[0]
        a = frames(base / p.get("output", "out") / f"{name}.mp4", starts[i] + .001, "")[0]
        r = frames(src, s[1] - .04, vf, 6)
        r = r[np.abs(r - a).mean((1, 2)).argmin()]  # nearest source frame
        return name, i + 1, s[0], max(np.abs(a.mean(1) - r.mean(1)).max(), abs(a[0].std() - r[0].std()))

    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(one, jobs))
    bad = [r for r in res if r[3] > LIMIT]
    print(f"{len(res)} shots, biggest change {max(r[3] for r in res):.2f} of 1023")
    for r in bad:
        print("COLOUR CHANGED: %s shot %d (%s) by %.1f" % r)
    missed = []
    if len(sys.argv) > 2:
        used = {Path(p["clips"][s[0]]["file"]).stem for _, _, s in jobs}
        missed = sorted(f.name for f in Path(sys.argv[2]).iterdir()
                        if f.suffix.lower() in (".mov", ".mp4") and f.stem not in used)
        for f in missed:
            print("NOT USED:", f)
    sys.exit(bool(bad or missed))


if __name__ == "__main__":
    main()
