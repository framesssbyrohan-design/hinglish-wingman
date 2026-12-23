# Hinglish Wingman

A Claude Code plugin that helps you write Hinge openers that sound like you, in Hinglish or English.

You type one line from someone's profile and what you really thought of it. It tidies that into two options in your texting style. You send it yourself.

```
You:     /wingman:opener  R. "Simple pleasures: chai and rain"
Wingman: What did you actually think when you read that? Rough is fine, or say skip.
You:     pakode ke bina kya baarish
Wingman: 1. chai aur baarish theek hai, pakode kaise bhool gaye
         2. pakode ke bina baarish count nahi hoti
```

*Made-up example.*

## What makes it different
- **Your thought first.** It starts from your reaction instead of a stock of pickup lines.
- **It can say no.** If an answer is too generic, it asks for another one.
- **Nothing invented.** It only uses facts you've given it.
- **No ban-bait.** It never logs in, swipes, reads your screen or sends anything.
- **Honest numbers.** A like counts toward your match rate only after 10 days, so quick matches can't inflate it.

## Install

You need [Claude Code](https://claude.com/claude-code) and Python 3.10 or later. In Claude Code, run:

```
/plugin marketplace add framesssbyrohan-design/hinglish-wingman
/plugin install wingman@hinglish-wingman
```

Then run `/wingman:setup`.

## Commands

| Command | What it does |
|---|---|
| `/wingman:setup` | Learns your style from a few quick picks |
| `/wingman:opener` | Two openers from an answer you type in |
| `/wingman:reply` | The next message, or advice to wait |
| `/wingman:profile` | Photo order, reshoot ideas and prompt rewrites for your own profile |
| `/wingman:results` | Logs likes and matches, and shows your match rate |

## Your data
- Your style notes and match log stay in `.hinglish-wingman` in your home folder, outside this repo. Set `HINGLISH_WINGMAN_HOME` to move them. Delete the folder to erase them.
- The match log stores nicknames, dates, styles and outcomes, and no messages.
- Whatever you type, and any of your own photos you share, goes to Claude, and Claude Code may keep its own session history. Use nicknames and leave out private details about other people.

## Will it get me matches?
No promises, and there's no evidence yet that it does. Photos and your profile usually matter more than an opener. The tracker compares lines you wrote yourself with ones it helped with, so you can find out for yourself. Give it at least 30 settled likes.

## Tests

```
python -m unittest discover -s tests
```

Not affiliated with Hinge or Anthropic. For adults only. [MIT licence](LICENSE).
