"""Count case-insensitive words in a UTF-8 text file."""

import argparse
import re
from collections import Counter
from pathlib import Path


def count_words(text: str) -> Counter[str]:
    """Return counts for alphabetic words, ignoring case."""
    words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", text.lower())
    return Counter(words)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to a UTF-8 text file")
    parser.add_argument("--top", type=int, default=10, help="number of common words to show")
    args = parser.parse_args()

    if args.top < 1:
        parser.error("--top must be at least 1")
    try:
        text = args.file.read_text(encoding="utf-8")
    except OSError as error:
        parser.error(f"cannot read {args.file}: {error}")

    for word, count in count_words(text).most_common(args.top):
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
