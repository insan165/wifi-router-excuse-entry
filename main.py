"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Writes one original router-voice excuse (at most 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt,
and prints the same line. Standard library only, no network.
"""

import os

LINE = (
    "Sorry I dropped your call — the microwave was screaming on my "
    "2.4GHz channel again, and I refuse to lose an argument to a soup heater."
)


def main() -> None:
    # Competition gate: exactly one line, 1-160 characters, real text.
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE == LINE.strip() and LINE.strip()
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
