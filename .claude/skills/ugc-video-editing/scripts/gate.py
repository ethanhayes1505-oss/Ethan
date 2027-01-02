"""Last check on the exact files about to be sent. Any failure means do not send.

python3 gate.py video.mp4 [more.mp4 ...]
"""
import json, subprocess, sys

WANT = {"codec_name": "h264", "pix_fmt": "yuv420p", "color_transfer": "bt709", "color_primaries": "bt709",
        "color_space": "bt709", "color_range": "tv", "width": 1080, "height": 1920}


def problems(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", path], capture_output=True, text=True)
    s = json.loads(r.stdout or "{}").get("streams", [])
    v = next((x for x in s if x["codec_type"] == "video"), None)
    if not v:
        return ["no video"]
    out = []
    if v.get("color_transfer") in ("arib-std-b67", "smpte2084"):
        out.append("TINT RISK: HDR without the phone's display data can look pale and too bright")
    out += [f"{k} is {v.get(k, 'missing')}, should be {w}" for k, w in WANT.items() if v.get(k) != w]
    if not any(x["codec_type"] == "audio" for x in s):
        out.append("no sound track")
    return out


bad = 0
for p in sys.argv[1:]:
    e = problems(p)
    bad += bool(e)
    print("DO NOT SEND" if e else "ok", p, *("\n   " + x for x in e))
sys.exit(bool(bad) or len(sys.argv) < 2)
