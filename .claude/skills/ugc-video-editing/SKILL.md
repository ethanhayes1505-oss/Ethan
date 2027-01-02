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
   - `colour`: set to `"original"` at the top level. This is the default. Clips are turned into normal colour the same way
     an iPhone does it (`scripts/phone.py`), so they look like the original footage. `whiten` and `gamma` are ignored.
   - `whiten`: 0-1, takes the purple tint off white products. Start at 0.5; too much turns grass and walls green.
   - `gamma`: optional, per clip. Below 1 darkens a clip that is brighter than the rest.
4. Run `python3 scripts/ugc.py project.json`. iPhone HDR colour is converted automatically.
5. Look at each `-check.jpg`, which shows the first and last frame of every shot.
6. Measure loudness: about -14 LUFS, peaks under -1.

## Before editing: write the brief down
- List every request from the client's messages and tick each off before sending. Later messages win.
- List every clip the client sent. Each one is used, or the user is told plainly which is not and why, before sending.
- If a clip won't upload, say so straight away. Don't quietly work around it.
- Text, captions and effects only where the client asked. Show a still of any new text style before making every video.

## On-screen text
- Small, slim and clean. Clients called heavy capitals "bulky" and boxed text looks cheap.
- If the client sends a font example, match it. One that worked: a thin Playfair Display Italic line over
  Barlow Condensed Black capitals, all white (`scripts/text.py`; both fonts are free in the `@fontsource` npm packages).
- White must look white, not grey. Use a soft shadow for contrast, never a box.
- Never put words over a logo, a face or writing on the product. Look at every shot; swap the shot if they clash.
- One line for a whole video stays up from the first frame to the last.

## Check before sending
- Run `python3 scripts/check.py project.json <folder of client clips>`. It fails if any colour moved or a clip was missed.
- Run `python3 scripts/gate.py <every file>` on the exact files being sent, including ones made by other scripts.
  Don't send anything or say "no filters" until both pass.
- Put a frame of the finished video beside the phone's own version of that clip and look at both: skin, whites, reds.
- Nothing blurry while the camera focuses. No empty shots, or the person leaving too early.
- No awkward framing. No near-identical shots back to back.
- White looks white and skin looks natural.
- A person must watch it with the sound on. Claude can't hear it, so say so.

## Mistakes to avoid
- Never deliver HDR. iPhone clips carry hidden Dolby Vision data that tells a screen how bright to go, and editing drops it.
  The video can then look pale and too bright, though the stored colours match. A client saw this as a "bright tint".
- Matching numbers don't prove it looks right on a phone. Ask for a look on an iPhone beside the original.
- Put white text and photos on after the colour change. Converting a finished HDR video turns white text grey.
- Never "correct" a clip's colour by guesswork; it looks like a filter. A clip not marked as HDR may only have lost its label:
  Google Vids exports keep the same values. Compare one against its original, then set `"source": "untagged-hdr"`.
- When sending a fixed version, say which old files to delete. Same-named versions get mixed up.
- Don't make it too bright. Texture should still show in white socks. A client noticed this straight away.
- Blurring or painting over old captions leaves smudges. Cover them with solid boxes.
- Heavy zooms on low-quality footage look soft.
