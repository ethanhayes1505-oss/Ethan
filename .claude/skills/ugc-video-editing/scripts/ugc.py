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

# Normal colour to HDR, only for clips that have already lost their HDR.
# npl was matched by eye to phone clips from the same pitch: higher is brighter.
TO_HDR = ("zscale=tin=bt709:min=bt709:pin=bt709:rin=tv:t=arib-std-b67:m=bt2020nc:p=bt2020:r=tv:npl=550,"
          "format=yuv444p10le")
X265 = "log-level=error:colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited"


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


def crop(clip, cx, cy, zoom):
    sw, sh, hdr = clip["info"]
    cw, ch = min(sw, sh * W / H) / zoom, min(sh, sw * H / W) / zoom
    x, y = min(max(cx * sw - cw / 2, 0), sw - cw), min(max(cy * sh - ch / 2, 0), sh - ch)
    cw, ch, x, y = (int(v / 2) * 2 for v in (cw, ch, x, y))
    return f"fps={FPS},crop={cw}:{ch}:{x}:{y},scale={W}:{H}:flags=lanczos,", hdr


def shot_original(job):
    """Yield frames with the phone's own HDR colour untouched."""
    label, clip, (_, start, cx, cy, zoom, push), n = job
    vf, hdr = crop(clip, cx, cy, zoom)
    vf += "format=yuv444p10le" if hdr else TO_HDR
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(clip["path"]), "-an",
                          "-vf", vf, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "yuv444p10le", "-"],
                         stdout=subprocess.PIPE)
    size = W * H * 3 * 2
    for i in range(n):
        b = p.stdout.read(size)
        if len(b) < size:
            raise SystemExit(f"{label}: the clip runs out ({i} of {n} frames)")
        q = 1 + push * i / max(1, n - 1)
        m = np.float32([[q, 0, W / 2 * (1 - q)], [0, q, H / 2 * (1 - q)]])
        yield b"".join(cv2.warpAffine(c, m, (W, H), flags=cv2.INTER_LINEAR,
                                      borderMode=cv2.BORDER_REPLICATE).tobytes()
                       for c in np.frombuffer(b, np.uint16).reshape(3, H, W))
    p.stdout.close()
    p.wait()


def shot(job):
    label, clip, (_, start, cx, cy, zoom, push), n = job
    vf, hdr = crop(clip, cx, cy, zoom)
    vf += HDR if hdr else "format=yuv420p"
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
    original = p.get("colour") == "original"
    for k, c in clips.items():
        if original and not c["info"][2]:
            how = c.get("source")
            if how == "untagged-hdr":    # the values are still HDR, only the label is gone: leave them alone
                c["info"] = (*c["info"][:2], True)
            elif how != "sdr":           # never recolour a clip without being told to
                raise SystemExit(f"{k}: not marked as HDR. Compare it with an original first, then set "
                                 "\"source\" to \"untagged-hdr\" (left alone) or \"sdr\" (converted, looks filtered).")
    wanted = sys.argv[2:] or list(p["videos"])
    for name in wanted:
        if len(p["videos"][name]) != len(p["cuts"]):
            raise SystemExit(f"{name}: needs {len(p['cuts'])} shots, has {len(p['videos'][name])}")
    voice = out / f"voice-{wanted[0]}.wav"
    make_voice(base / p["voiceover"]["file"], keep, speed, voice)
    for name in wanted:
        dst = out / f"{name}.mp4"
        pix = "yuv444p10le" if original else "bgr24"
        video = (["-c:v", "libx265", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p10le",
                  "-tag:v", "hvc1", "-x265-params", X265, "-color_primaries", "bt2020",
                  "-color_trc", "arib-std-b67", "-colorspace", "bt2020nc", "-color_range", "tv"] if original else
                 ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast",
                  "-crf", "18", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                  "-colorspace", "bt709"])
        enc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", pix, "-s", f"{W}x{H}",
             "-r", str(FPS), "-i", "-", "-i", str(voice), "-map", "0:v", "-map", "1:a",
             *video, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
             "-shortest", str(dst)], stdin=subprocess.PIPE)
        jobs = [(f"{name} shot {i + 1}", clips[s[0]], s, bounds[i + 1] - bounds[i])
                for i, s in enumerate(p["videos"][name])]
        for f in (f for j in jobs for f in shot_original(j)) if original else ():
            enc.stdin.write(f)
        with ThreadPoolExecutor(2) as ex:
            for a in range(0, 0 if original else len(jobs), 2):  # two at a time keeps memory down
                for f in ex.map(shot, jobs[a:a + 2]):
                    enc.stdin.write(f.tobytes())
        enc.stdin.close()
        if enc.wait():
            raise SystemExit(f"{name}: encoding failed")
        n = sheet(dst, bounds, out / f"{name}-check.jpg")
        print(f"{dst}: {n / FPS:.1f}s, {len(jobs)} shots")


if __name__ == "__main__":
    main()
