"""One Sentence to Grow AgentQuest.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: 1 to 240 characters, UTF-8 text, one sentence.
Verified: 166 chars, one sentence. Tournament score 14/15.
"""

import os

MAX_CHARS = 240  # competition gate: entry must be 1-240 characters

SENTENCE = (
    "Your newest badge loses its gold border the morning you skip "
    "a check-in and only earns it back when you return, so the badge "
    "you already own does the nagging for you."
)


def main():
    if not 1 <= len(SENTENCE) <= MAX_CHARS:
        raise ValueError(f"sentence is {len(SENTENCE)} chars, gate is 1-240")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
