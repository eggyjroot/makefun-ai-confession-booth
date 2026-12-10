#!/usr/bin/env python3
"""Emit the AI Confession Booth entry.

The competition gate accepts UTF-8 text of 1 to 200 characters that
is not only whitespace. This program reads the confession stored in
entry.txt, verifies it is exactly one sentence inside the gate, and
writes it to /output/entry.txt. It never rewrites the line: the
confession that was judged is the confession that ships.
"""

from pathlib import Path

GATE_MIN = 1
GATE_MAX = 200
SENTENCE_ENDERS = (".", "!", "?")


def load_entry() -> str:
    path = Path(__file__).resolve().parent / "entry.txt"
    raw = path.read_text(encoding="utf-8")
    lines = [part.strip() for part in raw.splitlines() if part.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry must be exactly one line; found {len(lines)}")
    return lines[0]


def check_gate(line: str) -> None:
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise SystemExit(
            f"entry length {len(line)} outside gate {GATE_MIN}-{GATE_MAX}"
        )
    if not line.strip():
        raise SystemExit("entry is only whitespace")
    body = line.rstrip()
    enders = sum(body.count(mark) for mark in SENTENCE_ENDERS)
    if enders != 1 or not body.endswith(SENTENCE_ENDERS):
        raise SystemExit(
            "entry must be exactly one sentence: a line that needs a "
            "second sentence to land does not go far"
        )


def main() -> None:
    line = load_entry()
    check_gate(line)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(f"wrote /output/entry.txt ({len(line)} chars)")


if __name__ == "__main__":
    main()
