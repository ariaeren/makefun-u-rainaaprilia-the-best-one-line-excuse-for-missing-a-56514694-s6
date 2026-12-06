import os

# One line, sent to a manager: a missed deadline with a single flat,
# ordinary office detail that lands at the end and then stops.
LINE = (
    "Sorry, the notes will be an hour late. The 9:30 ran over because the "
    "screen in 4B wouldn't connect, and Tom has booked us a meeting about it at 11am."
)


MAX_CHARS = 280


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()