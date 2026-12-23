---
name: opener
description: Write a real-sounding Hinglish or English opener for a Hinge or other dating app profile from prompt answers the user types in. Use when the user wants a first message, a comment on a like, or a line for someone's profile.
---

# Write an opener

Read and follow `${CLAUDE_PLUGIN_ROOT}/references/voice.md`.

Input: $ARGUMENTS

1. **Get the material.** You need at least one thing the match wrote. A nickname and a short photo note are optional. If there is nothing, ask for one prompt answer and stop there.
2. **Pick the best answer.** Choose the most specific one. If every answer is generic ("love to travel", "fluent in sarcasm"), say there's nothing to work with and ask for another. Don't write a line anyway.
3. **Get the user's thought.** Unless they already gave one, ask only: "What did you actually think when you read that? Rough is fine, or say skip." Wait for the answer.
4. **Write two options.** Build both on their thought and keep their words where they work. If they skipped, take two different angles. Run the final check on each.
5. **Reply in this shape and nothing more:**

   ```
   1. <line>
   2. <line>
   ```
   Then one short sentence naming your pick and why. Then: "Send it yourself, and tell me if you change it."

If the user changes a line or says it feels off, work out the general habit behind the edit ("drops the question", "prefers 'tum'"). Add it as one short bullet under "Learned from edits" in `profile.md`, unless it's already there. Keep at most 15 bullets, and don't store the line itself.

If they say they sent it, log it:

`python "${CLAUDE_PLUGIN_ROOT}/scripts/tracker.py" like "<nickname>" --style <tease|question|challenge|play-along|other> --by wingman`

Use `--by self` if they wrote the line without help. Keep only letters, numbers and spaces in the nickname.
