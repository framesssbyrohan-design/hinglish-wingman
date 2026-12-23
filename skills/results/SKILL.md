---
name: results
description: Log dating app likes, matches, replies and dates, and show an honest match rate. Use when the user says who they liked, who matched or replied, asks for their match rate, or asks which openers work.
---

# Track results

Input: $ARGUMENTS

Run the tracker with `python` (try `python3` or `py` if that is missing):

`python "${CLAUDE_PLUGIN_ROOT}/scripts/tracker.py" <command>`

| The user says | Command |
|---|---|
| Sent a like | `like "<nickname>" --style <style> --by <wingman or self>`, plus `--sent YYYY-MM-DD` if it wasn't today |
| They matched, replied, or a date is fixed | `match`, `reply` or `date`, then `"<nickname>"` |
| Delete someone | `forget "<nickname>"` |
| How am I doing? | `stats` |

Styles: `tease`, `question`, `challenge`, `play-along`, `other`. Keep only letters, numbers and spaces in the nickname, and never log full names.

With no input, run `stats`.

When you explain the numbers:
- A like counts toward the rate 10 days after it was sent, whether or not it matched. Until then it is waiting. This stops quick matches from making the rate look better than it is.
- Under 30 settled likes, say it's too early to judge. Don't name a best style or call a difference real.
- "By who wrote it" compares the user's own lines with this tool's. If their own do better, say so plainly.
- Never promise matches. Photos and the profile usually matter more than the opener.
