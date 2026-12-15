"""Write the one-line excuse for missing the 9 AM call to /output/entry.txt.

The excuse is a single line (101 characters) written verbatim, followed by
a trailing newline, so automated checks can read it as one line of text.
"""

import os

LINE = "Sorry I missed the 9 AM call — I was punctual in last week's link, updating an empty room like a pro."


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
