"""The Shampoo Bottle Heard It First: a late-reply excuse.

Gate: /output/entry.txt, UTF-8, 1-160 characters, one line,
no links, handles or personal details.
Judge order: reads as a genuine excuse for replying late;
makes a friend laugh and forgive on the spot; stealable.
Drafts are scored in that order. The winner turns the
universal shower-rehearsal into a tiny betrayal: the reply
was delivered, just to the wrong audience.
"""
import os

# (text, genuine_excuse, laugh_and_forgive, stealable)
DRAFTS = [
    (
        "Sorry I'm late replying, I composed a brilliant "
        "answer in the shower and forgot to actually send "
        "it to you afterwards.",
        5, 3, 3,
    ),
    (
        "Sorry \u2014 I wrote the perfect reply in the shower "
        "three days ago and only just realised the shampoo "
        "bottle was my only audience.",
        5, 5, 5,
    ),
    (
        "Sorry, I typed this reply in my head three days "
        "ago and genuinely thought I'd sent it - my brain "
        "marked it done and moved on.",
        5, 4, 4,
    ),
    (
        "Sorry, I opened this to reply, got distracted, "
        "and my phone has been judging me from the lock "
        "screen ever since.",
        5, 4, 3,
    ),
]

WEIGHTS = (16, 8, 4)


def chosen_text():
    ranked = sorted(
        DRAFTS,
        key=lambda d: (sum(w * s for w, s in zip(WEIGHTS, d[1:])),
                       -len(d[0])),
        reverse=True,
    )
    text = ranked[0][0]
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text
    assert "http" not in text and "@" not in text
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
