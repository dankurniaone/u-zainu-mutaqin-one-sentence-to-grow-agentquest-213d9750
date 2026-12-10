"""AgentQuest round 3: the check-in that recruits the next checker.

Mechanism change (not a rephrase): r2 was dated-badge scarcity at 7 a.m.
(first 100 check-ins mint a dated badge) — the whole round-2 neighborhood
(1149-1159) is badge/streak variants, so that family is saturated. r3 swaps
families entirely: a viral chain. The badge is only the carrier; the growth
engine is the share link inside it — one check-in pulls the next friend in
within the hour. Judge criteria: concrete (one hour, first friend, same badge),
buildable (share link on the minted badge), cause holds up (each check-in
recruits the next), works inside the existing badge/check-in loop, clear on
one reading.

Tournament (specificity/surprise/freshness, max 15):
- C1 midnight lottery, one-of-one Golden badge: 13
- C2 chain (WINNER): 14
- C3 7-day duel: 12
- C4 gift a spare check-in: 12
- C5 weekly crown: 10
- C6 gold profile frame: 10
- C7 double badges to gift: 12
- Incumbent r2 (dated badge, rank 1154/5008): 8
Final line verified 163 chars, inside the 1-240 gate, one sentence.
"""
import os

LINE = "Check in and your badge carries a link: the first friend who checks in through it within an hour mints the same badge too, so every check-in recruits the next one."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
