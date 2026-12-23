---
name: profile
description: Improve the user's own Hinge or dating app profile from their original photos and typed prompt answers. Use when the user wants help choosing or ordering photos, planning new photos, or rewriting prompts.
---

# Improve the user's own profile

Read and follow `${CLAUDE_PLUGIN_ROOT}/references/voice.md`. This is only for the user's own profile.

Input: $ARGUMENTS

1. **Get the material.** Ask for their original photos as files or a folder path, and their current prompts and answers as text. Dating apps may block screenshots, so don't ask for those. Either half alone is fine.
2. **Photos.** Look at each one. Judge light, sharpness, how clearly the face shows, whether it's obvious who the user is, variety, and what someone could comment on. Don't rate attractiveness or comment on their body.
   - Give an order of up to six, with a few words of reason each. The first should be a clear, recent photo of them alone.
   - Name which to drop and why.
   - List up to three gaps as shots they could really take: place, light, what they're doing.
   - Never suggest AI-generated photos or edits that change how they look.
3. **Prompts.** For each answer, say whether a stranger could easily reply to it. For weak ones, ask one question that would bring out a real detail, then rewrite using only what they said. Offer two versions, in their voice. If they mention a character limit, stay within it.
4. **Finish** with the three changes that matter most, in order.

Be honest and kind. If something is already good, leave it alone.
