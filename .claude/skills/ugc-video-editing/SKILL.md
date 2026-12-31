---
name: ugc-video-editing
description: Edit short vertical football videos from raw clips. Use for UGC product videos cut to a supplied voiceover, several versions from one voiceover, or match day and training edits.
---

# Football video editing

This repo is public. Never commit client footage, voiceovers, names, messages or pay.

## UGC style
- 10-20 seconds, 1080x1920, 30fps. No captions, music or effects unless the client asks.
- Quick clips of about 0.7-1.5 seconds under the client's voiceover.
- Several videos from one voiceover must open differently: product first, action first, getting ready.
- Match clips to the words: grip close-ups on "grip", sharp moves on "changing direction", the product on its name and at the end.

## Match day and training style
- Fast, funny and personal. Bold word-by-word captions in solid black boxes.
- A few sound effects, only on things you can see. Music well under the voice.

## Steps
1. Look at every clip in a grid of timestamped frames. Note the usable seconds.
2. Get word timings for the voiceover and find the silences.
3. Copy `example.json` outside this repo and fill it in:
   - `keep`: parts of the voiceover to keep, in seconds. Shorten pauses, never cut into a word.
   - `speed`: 1.0-1.08. Any faster may sound rushed.
   - `cuts`: when each shot starts, in raw voiceover seconds. The first equals the start of `keep`.
   - `videos`: one shot per cut, as `[clip, start, centre x, centre y, zoom, push in]`. Centres run 0-1.
   - `colour`: set to `"original"` at the top level to keep the phone's own HDR colour with no changes.
     This is the default: a client approved it and asked for it on every video. `whiten` and `gamma` are ignored. It renders slower.
   - `whiten`: 0-1, takes the purple tint off white products. Start at 0.5; too much turns grass and walls green.
   - `gamma`: optional, per clip. Below 1 darkens a clip that is brighter than the rest.
4. Run `python3 scripts/ugc.py project.json`. iPhone HDR colour is converted automatically.
5. Look at each `-check.jpg`, which shows the first and last frame of every shot.
6. Measure loudness: about -14 LUFS, peaks under -1.

## Check before sending
- Nothing blurry while the camera focuses. No empty shots, or the person leaving too early.
- No awkward framing. No near-identical shots back to back.
- White looks white and skin looks natural.
- A person must watch it with the sound on. Claude can't hear it, so say so.

## Mistakes to avoid
- Always ask for original files. Clips exported from other apps may have lost their HDR and won't match exactly.
- Don't make it too bright. Texture should still show in white socks. A client noticed this straight away.
- Blurring or painting over old captions leaves smudges. Cover them with solid boxes.
- Heavy zooms on low-quality footage look soft.
