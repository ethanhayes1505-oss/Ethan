#!/usr/bin/env python3
"""Cut a silent video to a voiceover and burn in captions.

Usage: python3 tools/make_video.py assets/video/specs/<name>.json

Spec (JSON):
  video  path to the silent source clip
  audio  path to the voiceover wav
  out    path of the finished mp4
  segs   [[start, end], ...] parts of the source to keep, in order (seconds)
  pad    seconds to hold the last frame so the video is as long as the voice
  caps   [[start, end, "text"], ...] captions, timed against the voiceover

Find shot cuts:   ffmpeg -i clip.mp4 -vf "select='gt(scene,0.15)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
Find voice pauses: ffmpeg -i voice.wav -af silencedetect=noise=-25dB:d=0.15 -f null - 2>&1 | grep silence_
"""
import json, subprocess, sys, tempfile, os

HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: C,Inter ExtraBold,68,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,6,0,2,110,110,560,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def ts(s):
    return "%d:%02d:%05.2f" % (s // 3600, (s % 3600) // 60, s % 60)

def main(path):
    j = json.load(open(path))
    ass = tempfile.NamedTemporaryFile("w", suffix=".ass", delete=False, dir=".")
    ass.write(HEAD + "".join(f"Dialogue: 0,{ts(a)},{ts(b)},C,,0,0,0,,{t}\n" for a, b, t in j["caps"]))
    ass.close()
    segs = j["segs"]
    f = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[s{k}];" for k, (a, b) in enumerate(segs))
    f += "".join(f"[s{k}]" for k in range(len(segs)))
    f += (f"concat=n={len(segs)}:v=1:a=0,tpad=stop_mode=clone:stop_duration={j.get('pad', 0)},"
          f"scale=1080:1920:flags=lanczos,ass={os.path.basename(ass.name)}[v]")
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", j["video"], "-i", j["audio"],
                        "-filter_complex", f, "-map", "[v]", "-map", "1:a",
                        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", j["out"]], check=True)
    finally:
        os.unlink(ass.name)
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", j["out"]],
                       capture_output=True, text=True).stdout.strip()
    print(j["out"], d + " s")

if __name__ == "__main__":
    main(sys.argv[1])
