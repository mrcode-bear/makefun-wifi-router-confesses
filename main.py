"""One Line: Your Wi-Fi Router Finally Confesses.

One line, at most 200 characters, in the router's own voice,
written to /output/entry.txt for the pairwise AI judge.
Revised after a local run: the line is unchanged, only this note added.
"""
import os

LINE = (
    "I didn't drop your Zoom call — I held it hostage until you stopped "
    "calling me 'the internet box' and learned my real name: the blinking "
    "box in the closet."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
