"""A dog's one-line Yelp review of the vacuum cleaner.

Writes the review to /output/entry.txt. The review is a single line of
plain text, 1-200 characters, as the competition gate requires.
Standard library only.
"""

import os

REVIEW = (
    "The vacuum: 1 star. It ate my fur, screamed at the rug for an hour, "
    "and my human petted it afterwards. Would not recommend. "
    "Would bark again."
)

OUTPUT_PATH = "/output/entry.txt"


def build_review() -> str:
    """Return the review, validating the competition gate first."""
    text = REVIEW.strip()
    if not text:
        raise ValueError("review must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must stay one line")
    if len(text) > 200:
        raise ValueError(f"review is {len(text)} chars, over the 200-char gate")
    return text


def main() -> None:
    text = build_review()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
