---
name: short-video
description: Make a short vertical video (organic post or ad) for Wrenfield or a client brand - angle and hook, voiceover, footage, cut to voice, burned-in captions. Use when asked to make, edit, caption or re-voice a short video, or to turn supplier/stock/phone footage into posts.
---

# Short video workflow

## Before making anything
1. Read `assets/video/hooks.csv` so new hooks build on what got views and do not repeat old ones.
2. Tell the user the angle and hook in one or two lines BEFORE generating. If generation costs Higgsfield credits, say how many.
3. Check the Higgsfield balance first (`balance`). A 15 s 720p clip on the default video model is about 105 credits (7 per second); a voiceover is about 1.

## Footage, cheapest first
- Supplier clips, free stock (Pexels, Pixabay), or the user's own phone footage: edit only, costs nothing. This is the route for daily volume.
- AI clips: for hooks only. Clean 3D look on a black background, `generate_audio: false`, 9:16, product reference media `4999a9e8-09bb-454c-8941-d125036cc677` as `image_references`, end on our brush. Write shots with second ranges.
- Never use clips taken from competitors or other people's videos.

## Voiceover
- Model `seed_audio_1_5`, preset voice Holden `3c9d6053-6334-592c-8997-4e325286af3f`, `speech_rate` 35, `batch_size` 1.
- Style: "Serious, low and direct, like someone telling you something you really ought to know. Steady, natural conversational pace with only brief pauses, no hype and no shouting. The last two sentences are calmer and reassuring."
- About 3 words per second at that rate. 35 words is about 12 s.
- Audio cannot be listened to here. Always tell the user the voice and timing need their ear.

## Cut and caption (free, local)
1. Find shot cuts and voice pauses (commands are in the docstring of `tools/make_video.py`).
2. Write a spec in `assets/video/specs/<name>.json` (video, audio, out, segs, pad, caps). Trim shots so each line of voice lands on its shot. Captions are lowercase, a few words each.
3. Run `python3 tools/make_video.py assets/video/specs/<name>.json`.
4. Pull a frame strip and look at it before sending.
5. Keep raw clips and voice in `assets/video/raw/` so re-edits cost nothing.

## Claims that are allowed (checked)
- Toothbrush bristles are nylon; nylon is plastic; tips split and shed with use.
- About 2.3 million microplastic particles a year come off one toothbrush (Wang et al. 2025, PMID 40680448). Do not say they enter the body.
- Plastic particles have been found in human blood (Leslie et al. 2022, PMID 35367073). Nobody knows the effect. Never say the toothbrush put them there.
- "About 300 toothbrushes in a lifetime" and "about 700 times a year" are arithmetic, not studies.
- No health promises, no "you have been harming your body", no fake reviews, no invented customer stories, no competitor names.

## After making
- Add a row to `assets/video/hooks.csv`.
- Commit and push.
