---
name: hook-log
description: Record and learn from how posted videos and ads performed. Use when the user sends view counts or ad numbers, asks which hooks are working, or asks for new hooks.
---

# Hook log

The record is `assets/video/hooks.csv`. One row per video.

Columns: `date_made, file, hook, angle, style, length_s, platform, date_posted, views, likes, comments, link_clicks, notes`

## When the user sends numbers
1. Fill in the row for that video (add a second row if it was posted on another platform).
2. Do not guess a number the user did not give. Leave it blank.
3. Commit and push.

## When asked what is working
- Rank by views per platform, and only compare videos that have been up at least 3 days.
- With fewer than about 10 posted videos, say it is too early to call a winner and give the leaders as hints only.
- Say which hooks share an angle, so the user can see if an angle (not just one line) is winning.

## When asked for new hooks
- Write variations on the top two angles and one new angle that has not been tried.
- Never repeat a hook already in the file.
- Keep every hook true (see the allowed claims in the short-video skill).

## For another client
Use the same columns in `clients/<client-name>/hooks.csv`. Never mix clients in one file.
