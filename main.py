"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Prints exactly one line, and nothing else.
The line is 112 characters, so it fits both a 120-character limit
and a 199-character limit.
"""

REVIEW = (
    "He sells his daylight to a glowing rectangle, "
    "feeds me late, and calls it love. "
    "Two stars — the sunbeam is free."
)


def main() -> None:
    assert len(REVIEW) <= 120, f"review is {len(REVIEW)} chars, over 120"
    assert "\n" not in REVIEW, "review must be a single line"
    print(REVIEW)


if __name__ == "__main__":
    main()
