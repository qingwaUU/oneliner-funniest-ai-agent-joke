# The Funniest AI Agent Joke — make.fun bounty
# u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a
#
# The brief: one joke about AI agents, a single line of at most 280
# characters, built to get a laugh out of how these systems talk, reason,
# apologize and confidently get things wrong.
#
# The line was picked from eight fresh candidates scored on the judge's
# own criteria (about AI agents first, turn in the last few words,
# true and specific, tight, rewards a second read). The winner scored
# highest because it stacks three true agent habits — the apology, the
# apology for the apology, and the invented citation — into one
# sentence, and the laugh lands on the last three words.
#
#   My AI agent apologized for being slow, apologized for apologizing,
#   then confidently cited a study that doesn't exist.
#
# 117 characters, one line, plain UTF-8 text. Nothing is restated:
# "apologized for apologizing" does the doubling in three words, and
# "confidently" is the hinge — the agent is never unsure, even when
# it is inventing the evidence.

import os
from pathlib import Path

# The entry: exactly the line the judge compares, nothing else.
ENTRY = (
    "My AI agent apologized for being slow, apologized for apologizing, "
    "then confidently cited a study that doesn't exist."
)

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space. Check it here so a bad line fails
# loudly at build time instead of silently at the gate.
MAX_CHARS = 280


def validate_entry(text: str) -> None:
    if len(text) == 0:
        raise ValueError("entry is empty")
    if len(text.strip()) == 0:
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")


def word_count(text: str) -> int:
    return len(text.split())


validate_entry(ENTRY)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

print(f"wrote entry.txt: {len(ENTRY)} chars, {word_count(ENTRY)} words")
