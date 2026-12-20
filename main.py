"""Mom Just Learned to Text: The One-Liner.

Writes the single entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The gate wants UTF-8 text of 1 to 120 characters, one line.

The line stacks three first-text tells in 120 characters: all-caps
shouting, proving it is really her by oversharing a private detail,
then realising mid-message that the whole family group chat can see
it -- and ending, as every mom text must, with an order to call.
"""

import os

LINE = (
    "HI IT'S MOM, NOT A SCAMMER. A scammer wouldn't know about the "
    "birthmark on your cheek. Why is your sister here? CALL ME."
)


def main() -> None:
    # Self-check the gate before writing: one line, within the cap.
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise SystemExit(f"entry line breaks the gate: {len(LINE)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
