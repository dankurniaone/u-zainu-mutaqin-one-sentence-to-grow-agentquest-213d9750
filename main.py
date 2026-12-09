#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest, round 2.

Writes one sentence to /output/entry.txt (or MAKEFUN_OUTPUT_DIR).
Stdlib only. The sentence proposes a daily first-100 dated badge:
a scarcity race that turns the morning check-in into a mint people
set an alarm for, instead of policing badges they already own.
The date on the badge is the point: each day's badge can only be
won that day, so missing a morning costs a mint you can never get back.
"""

import os

LINE = (
    "Every day at 7 a.m. the first 100 check-ins mint a dated badge "
    "that can never be minted again, so the check-in queue fills "
    "before breakfast and latecomers set an alarm for tomorrow."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
