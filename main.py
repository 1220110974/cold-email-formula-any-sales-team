#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Entry for the make.fun bounty of the same name. Writes one reusable
cold-email formula (at most 1000 characters) to /output/entry.txt.

Five drafts were compared against the published judge brief --
relevance, subject-line strength, opener personalisation, CTA
clarity, follow-up usefulness, and transfer to any product:
(1) pain + proof + a 15-minute call, (2) switching from a named
competitor, (3) an ultra-short three-line version, (4) a free
audit hook, (5) a wrong-person referral. Draft 1 won once it
borrowed draft 5's exit ramp and draft 3's reply-one-word CTA:
every placeholder carries a concrete example (a trigger, a metric
moving from X to Y in Z days), so a rep fills blanks instead of
inventing copy, and the same skeleton fits software, services or
hardware by swapping the bracketed nouns.

Run locally: python3 main.py
"""
import os
import sys

MAX_CHARS = 1000

ENTRY = """SUBJECT (pick 1): [FirstName], quick idea for [Company] / [Trigger] at [Company]? / [Metric] without [Pain] / 12 minutes on [Day]?

Hi [FirstName] — saw [specific trigger: e.g. you hired 3 SDRs in March / opened the Austin plant / launched X]. Teams at that stage usually lose [hours/$] to [pain: e.g. reps re-typing orders at 11 p.m.].

[Similar company] used [Product] to cut [metric] from [X] to [Y] in [Z days] — no rip-and-replace, live in [timeframe]. Happy to show the exact setup they used.

Worth a look? Reply "send" and I'll share the 2-minute teardown; or grab 12 minutes Tue 9:40 / Thu 14:10 [timezone]. Wrong person? A name is plenty — I'll close the loop.

— [Name], [Title], [Company] · [one-line proof or link]

FOLLOW-UP (Day 3): [FirstName], floating this up — if [pain] isn't a priority this quarter, reply "later" and I'll check back in [month]. If it is, the 2-minute teardown is ready to send. Either reply helps.

P.S. No deck, no pitch — teardown first."""


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def check(text):
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    for needle in ("SUBJECT", "FOLLOW-UP", "[FirstName]", "[Product]"):
        if needle not in text:
            raise ValueError(f"missing required part: {needle}")
    return text


def main():
    text = check(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
