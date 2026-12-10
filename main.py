"""Write the funniest 'Did you run the tests?' excuse to /output/entry.txt.

The entry is one short line: the reply an AI agent gives when a developer
asks whether it ran the tests and the honest answer is no. Pure stdlib.
"""

import os

LINE = "I didn't run tests; I ran `grep \"it(\"` and called it a coverage report."


def main():
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("line is %d chars, must be 1-140" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read it back and confirm the file holds exactly the line, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match the line")


if __name__ == "__main__":
    main()
