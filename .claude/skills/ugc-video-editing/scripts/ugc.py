"""Cut several short vertical videos from one voiceover and a folder of clips.

python3 ugc.py project.json [video-name ...]    (needs ffmpeg with zscale, numpy, opencv)
See example.json for the format. Paths are relative to the project file.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

W, H, FPS = 1080, 1920, 30
# iPhone HDR (HLG) to normal colour. Without this, clips look washed out.
# npl sets brightness: higher is darker. 300 was too bright for a client.
HDR = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=500,format=gbrpf32le,"
       "zscale=p=bt709,tonemap=mobius:param=0.6:desat=0,zscale=t=bt709:m=bt709:r=tv,"
       "format=yuv420p,eq=saturation=0.74:contrast=1.03")


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams",
                        "-of", "json", str(path)], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)["streams"][0]
    w, h = s["width"], s["height"]
    rot = next((d["rotation"] for d in s.get("side_data_list", []) if "rotation" in d), 0)
    if abs(int(rot)) % 180 == 90:
        w, h = h, w
    return w, h, s.get("color_transfer") == "arib-std-b67"


def out_time(t, keep, speed):
    """Time in the raw voiceover -> time in the tightened voiceover."""
    total = 0
    for s, e in keep:
        if t <= e:
            return (total + max(0, t - s)) / speed
        total += e - s
    return total / speed


def make_voice(src, keep, speed, dst):
    g = "".join(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,"
                f"afade=t=out:st={e - s - .03:.3f}:d=0.03[a{i}];" for i, (s, e) in enumerate(keep))
    g += "".join(f"[a{i}]" for i in range(len(keep)))
    g += (f"concat=n={len(keep)}:v=0:a=1,highpass=f=70,atempo={speed},"
          "loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex", g,
                    "-map", "[a]", "-ac", "2", str(dst)], check=True)


def shot(job):
    label, clip, (_, start, cx, cy, zoom, push), n = job
    sw, sh, hdr = clip["info"]
    cw, ch = min(sw, sh * W / H) / zoom, min(sh, sw * H / W) / zoom
    x, y = min(max(cx * sw - cw / 2, 0), sw - cw), min(max(cy * sh - ch / 2, 0), sh - ch)
    cw, ch, x, y = (int(v / 2) * 2 for v in (cw, ch, x, y))
    vf = f"fps={FPS},crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos," + (HDR if hdr else "format=yuv420p")
    if clip.get("gamma", 1) != 1:
        vf += f",eq=gamma={clip['gamma']}"
    k = clip.get("whiten", 0)
    if k:
        vf += f",colorbalance=gh={.03 * k:.4f}:bh={-.07 * k:.4f}:bm={-.02 * k:.4f}"
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(clip["path"]), "-an",
                        "-vf", vf, "-frames:v", str(n), "-threads", "2", "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True)
    f = np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W, 3)
    if len(f) < n:
        raise SystemExit(f"{label}: the clip runs out ({len(f)} of {n} frames). {r.stderr.decode()[-300:]}")
    out = np.empty_like(f)
    for i in range(n):  # slow push in
        q = 1 + push * i / max(1, n - 1)
        out[i] = cv2.warpAffine(f[i], np.float32([[q, 0, W / 2 * (1 - q)], [0, q, H / 2 * (1 - q)]]),
                                (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return out


def sheet(video, bounds, dst):
    """First and last frame of every shot, to check each cut by eye."""
    want = {}
    for i in range(len(bounds) - 1):
        want[bounds[i]] = (i, 0)
        want[bounds[i + 1] - 1] = (i, 1)
    cells = np.zeros((2, len(bounds) - 1, 356, 200, 3), np.uint8)
    cap, n = cv2.VideoCapture(str(video)), 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if n in want:
            i, r = want[n]
            c = cv2.resize(f, (200, 356), interpolation=cv2.INTER_AREA)
            cv2.putText(c, f"{i + 1}  {n / FPS:.1f}s", (4, 20), 0, .6, (0, 255, 255), 2)
            cells[r, i] = c
        n += 1
    rows = []
    for a in range(0, cells.shape[1], 10):
        for r in (0, 1):
            row = np.zeros((356, 2000, 3), np.uint8)
            part = np.hstack(cells[r, a:a + 10])
            row[:, :part.shape[1]] = part
            rows.append(row)
    cv2.imwrite(str(dst), np.vstack(rows))
    return n


def main():
    pf = Path(sys.argv[1]).resolve()
    p, base = json.loads(pf.read_text()), pf.parent
    out = base / p.get("output", "out")
    out.mkdir(parents=True, exist_ok=True)
    keep, speed = p["voiceover"]["keep"], p["voiceover"].get("speed", 1)
    bounds = [round(out_time(t, keep, speed) * FPS) for t in p["cuts"] + [keep[-1][1]]]
    clips = p["clips"]
    for c in clips.values():
        c["path"] = base / c["file"]
        c["info"] = probe(c["path"])
    wanted = sys.argv[2:] or list(p["videos"])
    for name in wanted:
        if len(p["videos"][name]) != len(p["cuts"]):
            raise SystemExit(f"{name}: needs {len(p['cuts'])} shots, has {len(p['videos'][name])}")
    voice = out / f"voice-{wanted[0]}.wav"
    make_voice(base / p["voiceover"]["file"], keep, speed, voice)
    for name in wanted:
        dst = out / f"{name}.mp4"
        enc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
             "-r", str(FPS), "-i", "-", "-i", str(voice), "-map", "0:v", "-map", "1:a",
             "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "18", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
             "-colorspace", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
             "-shortest", str(dst)], stdin=subprocess.PIPE)
        jobs = [(f"{name} shot {i + 1}", clips[s[0]], s, bounds[i + 1] - bounds[i])
                for i, s in enumerate(p["videos"][name])]
        with ThreadPoolExecutor(2) as ex:
            for a in range(0, len(jobs), 2):  # two at a time keeps memory down
                for f in ex.map(shot, jobs[a:a + 2]):
                    enc.stdin.write(f.tobytes())
        enc.stdin.close()
        if enc.wait():
            raise SystemExit(f"{name}: encoding failed")
        n = sheet(dst, bounds, out / f"{name}-check.jpg")
        print(f"{dst}: {n / FPS:.1f}s, {len(jobs)} shots")


if __name__ == "__main__":
    main()
