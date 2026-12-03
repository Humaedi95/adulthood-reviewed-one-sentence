#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-sentence product review of adulthood to /output/entry.txt.

The review keeps the voice of a one-star store review: a buyer's complaint
about the product called adulthood, naming the specific adult pains (rent,
exhaustion, missing instructions) in as few words as possible.

The sentence itself is a fixed constant below; nothing here generates or
rephrases it. The checks in main() only guard the entry rules — one line,
one sentence, at most 160 characters and 25 words — so the file written to
/output/entry.txt is always exactly that sentence plus a trailing newline.
"""

from pathlib import Path

# The entry, word for word. Kept as one constant so the review can never
# drift between runs: the same sentence is validated and written every time.
SENTENCE = (
    "One star: adulthood promised freedom, then charged me rent, "
    "auto-renewed my exhaustion, and never sent the instructions."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    sentence = SENTENCE.strip()
    # Guard the entry rules before writing anything, so a bad sentence
    # fails loudly instead of producing a file that would be rejected.
    if not sentence:
        raise ValueError("entry sentence must not be blank")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry sentence must be a single line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry sentence must be exactly one sentence")
    encoded = sentence.encode("utf-8")
    if not 1 <= len(encoded) <= 160:
        raise ValueError("entry sentence must be 1-160 UTF-8 characters")
    if len(sentence.split()) > 25:
        raise ValueError("entry sentence must be at most 25 words")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != sentence + "\n":
        raise ValueError("written entry does not match the sentence")


if __name__ == "__main__":
    main()
