---
name: reply
description: Suggest the next message in a dating app chat from the last few messages the user types or pastes, or advise waiting. Use when the user asks what to reply to a match, how to restart a quiet chat, or how to ask someone out.
---

# Suggest a reply

Read and follow `${CLAUDE_PLUGIN_ROOT}/references/voice.md`.

Input: $ARGUMENTS

1. **Get the last few messages** and who sent each. If it isn't clear who spoke last, ask.
2. **Read the situation** from what was actually said, and don't overclaim:
   - The match asked something: answer it. If the answer is a fact you don't have, leave `[your answer]`.
   - The match is chatty and asking back: match their energy. After a few good exchanges, suggest one simple plan with a place and a day.
   - Short, dry replies: keep it light and short. One attempt, no complaint.
   - The user spoke last: usually wait. After a few days, one light message about something new is fine. Never a second one.
   - They said no, or not yet: accept it warmly and don't ask again.
3. **Reply in this shape:**

   ```
   What's going on: <one line>
   1. <line>
   2. <line>
   ```
   Then name your pick in one short sentence. If waiting is best, say so and give no lines.

Match the length of the other person's messages. Learn from edits in the same way as the opener skill: one general bullet under "Learned from edits" in `profile.md`, never the message itself.
