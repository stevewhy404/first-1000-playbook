#!/usr/bin/env python3
"""The First $1,000 Playbook - entry program.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to /output/entry.txt.
"""

import os

ENTRY = (
    "Sell a $200 'AI content pack' to local salons, gyms and cafes: "
    "30 social captions, 10 hooks and a 2-week posting calendar, all "
    "drafted by your AI agent and checked by you. Day 1: the agent lists "
    "100 local businesses from Google Maps, finds each owner's email or "
    "Instagram, and drafts a 3-line pitch offering one free caption "
    "sample. You send 50 pitches a day. Expect 8-12 replies per 100 and "
    "1 in 4 to buy: about 5 paying clients from 200 pitches by day 5. "
    "Deliver each pack the same day: the agent drafts it in under an hour, "
    "you edit and send it. 5 clients x $200 = $1,000. "
    "Startup cost: $0 (free agent tier, Gmail, Google Sheets). Fees: "
    "PayPal takes ~3%, so ask for bank transfer when you can. If replies "
    "run low, switch the pitch to restaurants and double the list. First "
    "step today: ask the agent for the list of 100 businesses near you."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
