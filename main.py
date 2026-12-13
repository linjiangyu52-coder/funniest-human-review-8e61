"""One-line product review of being human.

The whole human experience, reviewed like a shipped product: a single
sentence of 25 words or fewer that closes with a star rating, written
to /output/entry.txt for the judge.
"""

import os

# The joke: the body is hardware with terrible specs -- a battery that
# dies every night and storage that loses your childhood -- yet the one
# file it never deletes is a single embarrassing moment, kept forever
# in perfect resolution. Two stars: it works, barely, and the archive
# policy is unforgivable.
REVIEW = (
    "Battery dies every night and storage deletes your childhood but "
    "keeps one embarrassing moment from 2014 in perfect 4K: ★★☆☆☆"
)

MAX_WORDS = 25
MAX_CHARS = 180


def check(review: str) -> None:
    """Fail loudly if the review breaks the competition's caps."""
    assert review.strip(), "review must not be blank"
    assert len(review) <= MAX_CHARS, f"over {MAX_CHARS} characters"
    words = review.replace(":", " ").split()
    assert len(words) <= MAX_WORDS, f"over {MAX_WORDS} words: {len(words)}"
    assert review.rstrip()[-1] in "★☆", "must close with a star rating"
    assert review.count("★") + review.count("☆") == 5, "five-star scale"


def main() -> None:
    check(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
