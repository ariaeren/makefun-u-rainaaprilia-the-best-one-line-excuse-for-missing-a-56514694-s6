import os

# One line, sent to a manager: a missed deadline with a single flat,
# ordinary office detail that lands at the end and then stops.
LINE = (
    "Sorry, the notes will be an hour late. The 9:30 ran over because the "
    "screen in 4B wouldn't connect, and then we had a meeting about the screen."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()