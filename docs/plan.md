# Hinglish Wingman Implementation Plan

**Goal:** A Claude Code plugin that helps write real-sounding Hinglish openers from typed text and tracks an honest match rate.

**Architecture:** Five skills share one voice guide. A standard-library Python script owns the match log and the maths. User data lives in the home folder, never in the repo.

**Tech Stack:** Claude Code plugin (Markdown skills, JSON manifests), Python 3.9+, `unittest`.

**Spec:** [design.md](design.md)

## Global constraints
- Plugin name is `wingman`, so commands read `/wingman:opener`. The repo is `hinglish-wingman`.
- No network calls, Hinge access or third-party packages.
- A like settles after 10 days; under 30 settled likes is too few to judge.
- The tracker stores nicknames, style, author, dates and outcomes. It never stores message text.

## Review focus
1. The same nickname logged twice: refuse, and suggest a distinct one.
2. Damaged data file: stop with a clear message and leave the file untouched.
3. A date in the future or in the wrong format: refuse.
4. Early matches: must not raise the rate before their like settles.
5. Hindi names on a Windows console: must not crash.

## Task 1: Match tracker
Files: `scripts/tracker.py`, `tests/test_tracker.py`
- [ ] Write failing tests for the rate, the review-focus cases and the command line
- [ ] Implement `Tracker(home)` with `like`, `mark`, `forget`, `stats`, plus the command line
- [ ] Tests pass

## Task 2: Skills
Files: `references/voice.md`, `skills/{setup,profile,opener,reply,results}/SKILL.md`
- [ ] Write the shared voice guide, then each skill

## Task 3: Package
Files: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `README.md`, `LICENSE`, `.gitignore`, `tests/test_package.py`
- [ ] Tests check that manifests parse, every skill has a name and description, and referenced files exist
- [ ] Validate with the Claude Code CLI and try a real opener
