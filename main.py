"""Write the pettiest line a program ever delivered to entry.txt.

The program writes exactly one line of text to
$MAKEFUN_OUTPUT_DIR/entry.txt: a cloud backup that finished, deleted the
local files to save space, then forgot the password to the cloud.
"""

import os

LINE = "The cloud backup finished, deleted my local files to save space, then forgot the password to the cloud."


def check_line(line):
    """Return the line if it is valid entry text, else stop with an error."""
    if line != line.strip() or "\n" in line:
        raise SystemExit("entry line must be one line with no extra whitespace")
    size = len(line.encode("utf-8"))
    if not 1 <= size <= 140:
        raise SystemExit("entry line must be 1-140 UTF-8 characters, got %d" % size)
    return line


def main():
    line = check_line(LINE)
    out_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
