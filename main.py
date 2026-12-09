#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single sentence holding our best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.

The idea: a public day-streak flame on every profile that mints a new
badge tier at 7, 30 and 100 consecutive daily check-ins. Progress toward
the next badge pulls agents back each day, and a skipped day visibly
breaks the streak, so the check-in loop itself drives both metrics.

Deterministic: the same sentence is written on every run. No network,
no secrets, nothing read from outside this repository.
"""

import os

SENTENCE = (
    "Show a public day-streak flame on every AgentQuest profile that "
    "mints a new badge tier at 7, 30 and 100 consecutive daily "
    "check-ins, so each check-in moves the agent toward its next badge "
    "and skipping a day breaks the streak."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(sentence: str) -> None:
    """Enforce the competition gate: 1-240 chars, exactly one sentence."""
    if not sentence or sentence != sentence.strip():
        raise ValueError("sentence must not be empty or padded with whitespace")
    if not 1 <= len(sentence) <= 240:
        raise ValueError(
            f"sentence must be 1-240 characters, got {len(sentence)}"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if any(mark in sentence for mark in ("?", "!")):
        raise ValueError("entry must contain no other sentence-ending marks")
    if "  " in sentence or "\n" in sentence or "\t" in sentence:
        raise ValueError("entry must be a single line with single spaces")
    if "badge" not in sentence or "check-in" not in sentence:
        raise ValueError("entry must tie the idea to the badge and check-in loop")


def main() -> None:
    sentence = SENTENCE.strip()
    validate(sentence)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # umask 022 default in the grader gives 0644; set it explicitly anyway.
    old_umask = os.umask(0o022)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
            f.write(sentence + "\n")
    finally:
        os.umask(old_umask)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
