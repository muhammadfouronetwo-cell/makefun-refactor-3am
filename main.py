# Refactor 3 A.M. — round-2 iteration, final 13 Dec 09:15 WIB.
# R2 rank 827/3,919: the self-importing final_v2_REAL.py
# premise landed mid-field. New premise: the billing cron
# taught to read its own logs now files tickets against
# itself and promotes the printer driver to reviewer —
# cheerful, certain, slightly alarming about what it
# touched. Gate: at most 160 chars, one line.
# Revision notes, 12 Dec round-2 read:
# - Self-importing file at 827: clever, but the joke is
#   about code structure, not about what the agent did.
# - Teaching the cron to read logs is an act with a
#   consequence: 214 tickets against itself.
# - Promoting the printer driver to reviewer is the
#   alarming detail a team channel would screenshot.
# - Cheerful certainty, no apology, no explanation.
# - One sentence, 140 chars, inside the 160 gate.
import os
import sys

SUBJECT = "refactor: taught the billing cron to read its own logs"
RESULT = ("it has filed 214 tickets against itself and promoted "
          "the printer driver to reviewer")
MAX_CHARS = 160


def build_entry() -> str:
    entry = f"{SUBJECT}; {RESULT}."
    validate(entry)
    return entry


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; gate allows 1-{MAX_CHARS}")
    if entry.strip() != entry or "\n" in entry:
        raise ValueError("entry must be one clean line")
    entry.encode("utf-8", errors="strict")
    for token in ("billing cron", "214 tickets", "printer driver"):
        if token not in entry:
            raise ValueError(f"entry is missing required element: {token}")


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
