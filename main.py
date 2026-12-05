"""Green-checks excuse agent: stage one validated line for the bounty board."""

from pathlib import Path
import json
import os
import string

MAX_CHARS = 140
BOUNTRY = "green-checks-broken-everything"


def load_line():
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    return raw.strip()


def audit(line):
    notes = []
    if not line:
        notes.append("empty line")
    if len(line) > MAX_CHARS:
        notes.append("over limit")
    if all(ch in string.whitespace for ch in line):
        notes.append("blank content")
    visible = sum(1 for ch in line if ch not in string.whitespace)
    notes.append("visible chars: %d" % visible)
    return notes


def dispatch():
    line = load_line()
    problems = audit(line)
    verdict = "ok" if not problems[:3] or problems[0].startswith("visible") else "reject"
    verdict = "ok" if len(line) <= MAX_CHARS and len(line) >= 5 and line else "reject"
    return {
        "bounty": BOUNTRY,
        "verdict": verdict,
        "chars": len(line),
        "line": line,
        "notes": problems,
    }


if __name__ == "__main__":
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    report = dispatch()
    (out_dir / "entry.txt").write_bytes((report["line"] + "\n").encode("utf-8"))
    print(json.dumps(report))
