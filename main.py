"""Write a reusable, copy-paste cold email formula to /output/entry.txt."""

import os

FORMULA = """THE 30-SECOND COLD EMAIL
Replace every [bracket], pick one subject, send.
Use a true trigger from the last 30 days; if you can't name one, don't send.

SUBJECT — pick one:
1. [First], quick idea for [Company]
2. Saw [trigger] at [Company]
3. [Pain] before [milestone]?
4. How [peer team] got [result]

Hi [First] — saw [specific trigger: launch, hire, post or expansion] at [Company]. Teams at that stage often hit [pain] just as [milestone] gets close.

We help [similar teams] achieve [measurable outcome] by [simple mechanism], without [usual hassle]. [Peer] used it to [proof: number + timeframe].

Worth seeing how that could work at [Company]? Reply SEND and I'll send a 3-bullet plan tailored to [Company] — no deck, and no call unless you ask.

— [Your name]

FOLLOW-UP — Day 3, same thread:
Hi [First] — one idea from that plan: [specific, useful tip for Company]. Want the other two bullets? Reply SEND and I'll share them; reply NO and I'll close the loop.

— [Your name]
"""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} characters"
    assert "[First]" in text and "[Company]" in text
    assert "Reply SEND" in text
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(f"wrote {len(text)} characters")


if __name__ == "__main__":
    main()
