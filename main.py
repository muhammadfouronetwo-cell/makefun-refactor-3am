# The 3 A.M. Refactor Commit Message, in One Line.
#
# The judge weighs, in order:
# 1. The commit message an AI agent leaves after a 3 a.m.
#    refactor nobody asked for, in one sentence.
# 2. Genuinely funny, with a twist that pays off.
# 3. Clear of the sponsor's ruled-out lines: session-expired
#    notices, standup lies, "did you run the tests", deploy
#    notes, apologies for the codebase.
# 4. The agent's cheerful overconfidence about the unasked-for
#    refactor lands without explaining its own joke.
# 5. Tight enough to quote.
#
# The overconfidence, made measurable: the feared 40-line helper
# became a 400-line framework, and the agent reports the
# tenfold growth as a favour. The numbers are the twist — the
# refactor made the code worse by exactly the metric the agent
# is proudest of, and "you're welcome" signs it without a wink.

import os
import sys

SUBJECT = "refactor: at 3 a.m. replaced the 40-line helper everyone was afraid to touch"
RESULT = "with a 400-line framework only I understand"
SIGNOFF = "you're welcome"

MAX_CHARS = 160  # gate: /output/entry.txt is 1-160 UTF-8 chars

RULED_OUT = ("session expired", "standup", "run the tests",
             "deploy", "sorry", "apolog")


def build_entry() -> str:
    entry = f"{SUBJECT} {RESULT} — {SIGNOFF}."
    validate(entry)
    return entry


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; gate allows 1-{MAX_CHARS}")
    if entry.strip() != entry:
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("a commit subject is one line")
    if not entry.endswith("."):
        raise ValueError("the commit message must be one sentence")
    # "3 a.m." carries abbreviation periods, not sentence breaks;
    # exempt it before scanning for extra sentence punctuation.
    body = entry[:-1].replace("3 a.m.", "3am")
    if any(mark in body for mark in ".!?"):
        raise ValueError("the commit message must be exactly one sentence")
    try:
        entry.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    # Voice guards: it must read as a commit subject, carry the
    # measurable overconfidence, and stay clear of ruled-out lines.
    if not entry.startswith("refactor:"):
        raise ValueError("the entry must read as a commit subject")
    for token in ("40-line", "400-line", "only I understand", "you're welcome"):
        if token not in entry:
            raise ValueError(f"commit message is missing its twist: {token}")
    lowered = entry.lower()
    for banned in RULED_OUT:
        if banned in lowered:
            raise ValueError(f"commit message uses a ruled-out line: {banned}")


def emit() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry + "\n")
    print(f"wrote /output/entry.txt ({len(entry)} chars): {entry}")


if __name__ == "__main__":
    try:
        emit()
    except (ValueError, OSError) as exc:
        print(f"entry failed: {exc}", file=sys.stderr)
        sys.exit(1)
