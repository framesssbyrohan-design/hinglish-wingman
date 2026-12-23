"""Local match log for Hinglish Wingman.

Stores a nickname, the opener's style, who wrote it, the date and the outcome.
Never stores message text, and never touches the network.
"""

import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path

SETTLE_DAYS = 10   # a like counts toward the rate only after this, whatever its outcome
MIN_SETTLED = 30   # below this a rate is mostly luck
STYLES = ("tease", "question", "challenge", "play-along", "other")
AUTHORS = ("wingman", "self")
OUTCOMES = ("match", "reply", "date")   # each one implies those before it


class TrackerError(Exception):
    pass


def data_home() -> Path:
    return Path(os.environ.get("HINGLISH_WINGMAN_HOME") or Path.home() / ".hinglish-wingman")


def _parse_date(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except (TypeError, ValueError):
        raise TrackerError(f"'{text}' is not a date. Use YYYY-MM-DD.") from None


def _clean(name: str) -> str:
    name = " ".join(name.split())
    if not name:
        raise TrackerError("Give a nickname or initial.")
    return name


class Tracker:
    def __init__(self, home: Path, today: date | None = None):
        self.path = Path(home) / "likes.json"
        self.today = today or date.today()

    def _load(self) -> list[dict]:
        if not self.path.exists():
            return []
        try:
            likes = json.loads(self.path.read_text(encoding="utf-8"))["likes"]
            for entry in likes:
                date.fromisoformat(entry["sent"])
                if not (isinstance(entry["name"], str) and entry["style"] in STYLES
                        and entry["by"] in AUTHORS and entry["outcome"] in (None, *OUTCOMES)):
                    raise ValueError
            return likes
        except (ValueError, KeyError, TypeError):
            raise TrackerError(f"The log is damaged, so nothing was changed: {self.path}") from None

    def _save(self, likes: list[dict]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps({"likes": likes}, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(self.path)

    @staticmethod
    def _find(likes: list[dict], name: str) -> dict | None:
        key = _clean(name).casefold()
        return next((x for x in likes if x["name"].casefold() == key), None)

    def like(self, name: str, style: str = "other", by: str = "wingman", sent: str | None = None) -> dict:
        name = _clean(name)
        day = _parse_date(sent) if sent else self.today
        if day > self.today:
            raise TrackerError(f"{day} is in the future.")
        likes = self._load()
        if self._find(likes, name):
            raise TrackerError(f"'{name}' is already logged. Use something distinct, like '{name} 2'.")
        entry = {"name": name, "style": style, "by": by, "sent": day.isoformat(), "outcome": None}
        likes.append(entry)
        self._save(likes)
        return entry

    def mark(self, name: str, outcome: str) -> dict:
        likes = self._load()
        entry = self._find(likes, name)
        if entry is None:
            raise TrackerError(f"No like logged for '{name}'.")
        if entry["outcome"] is None or OUTCOMES.index(outcome) > OUTCOMES.index(entry["outcome"]):
            entry["outcome"] = outcome
            self._save(likes)
        return entry

    def forget(self, name: str) -> None:
        likes = self._load()
        entry = self._find(likes, name)
        if entry is None:
            raise TrackerError(f"No like logged for '{name}'.")
        likes.remove(entry)
        self._save(likes)

    def _tally(self, likes: list[dict]) -> dict:
        def reached(rows, outcome):
            return sum(1 for x in rows if x["outcome"] in OUTCOMES[OUTCOMES.index(outcome):])

        settled = [x for x in likes if (self.today - date.fromisoformat(x["sent"])).days >= SETTLE_DAYS]
        return {
            "sent": len(likes), "settled": len(settled), "waiting": len(likes) - len(settled),
            "matches": reached(likes, "match"), "replies": reached(likes, "reply"), "dates": reached(likes, "date"),
            "settled_matches": reached(settled, "match"),
            "match_rate": reached(settled, "match") / len(settled) if settled else None,
            "enough": len(settled) >= MIN_SETTLED,
        }

    def stats(self) -> dict:
        likes = self._load()

        def group(field, values):
            return {v: self._tally(rows) for v in values if (rows := [x for x in likes if x[field] == v])}

        return {"overall": self._tally(likes), "by_style": group("style", STYLES), "by_author": group("by", AUTHORS)}


def _rate(t: dict) -> str:
    if not t["settled"]:
        return "no settled likes yet"
    text = f"{t['match_rate']:.0%} ({t['settled_matches']} of {t['settled']} settled)"
    return text if t["enough"] else f"{text}, too few to judge"


def report(stats: dict) -> str:
    o = stats["overall"]
    lines = [f"Likes sent: {o['sent']} ({o['waiting']} still waiting, under {SETTLE_DAYS} days old)",
             f"So far: {o['matches']} matches, {o['replies']} replies, {o['dates']} dates",
             f"Match rate: {_rate(o)}"]
    if not o["enough"]:
        lines.append(f"{o['settled']} settled likes is too few to judge. Aim for {MIN_SETTLED} or more.")
    for title, key in (("By style", "by_style"), ("By who wrote it", "by_author")):
        if stats[key]:
            lines += ["", title] + [f"  {name}: {_rate(t)}" for name, t in stats[key].items()]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="tracker.py", description="Local match log for Hinglish Wingman")
    sub = parser.add_subparsers(dest="command", required=True)
    like = sub.add_parser("like", help="log a like you sent")
    like.add_argument("name")
    like.add_argument("--style", choices=STYLES, default="other")
    like.add_argument("--by", choices=AUTHORS, default="wingman", help="who wrote the opener")
    like.add_argument("--sent", metavar="YYYY-MM-DD")
    for outcome in OUTCOMES:
        sub.add_parser(outcome, help=f"record a {outcome}").add_argument("name")
    sub.add_parser("forget", help="delete someone from the log").add_argument("name")
    stats = sub.add_parser("stats", help="show your match rate")
    stats.add_argument("--json", action="store_true")
    sub.add_parser("home", help="create and print the data folder")
    args = parser.parse_args(argv)

    home = data_home()
    tracker = Tracker(home)
    try:
        if args.command == "home":
            home.mkdir(parents=True, exist_ok=True)
            print(home)
        elif args.command == "like":
            entry = tracker.like(args.name, args.style, args.by, args.sent)
            print(f"Logged {entry['name']} ({entry['style']}, by {entry['by']}, {entry['sent']})")
        elif args.command == "forget":
            tracker.forget(args.name)
            print("Deleted from the log")
        elif args.command == "stats":
            data = tracker.stats()
            print(json.dumps(data, indent=1) if args.json else report(data))
        else:
            entry = tracker.mark(args.name, args.command)
            print(f"{entry['name']}: {entry['outcome']}")
    except (TrackerError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
