"""The Song on Repeat in Your Headphones the Longest: one line.

Push v2 after round1 1,433/1,658, round2 29 Dec 00:00 WIB: Mr. Brightside was saturated on the board; Toto Africa with blessed-rains paperwork is fresher and funnier.
"""

import os

TEXT = '"Africa" by Toto — I\'ve blessed the rains 400 times and my kitchen still isn\'t the Serengeti, but the chorus keeps filing the paperwork.'
# gate: one line, verified locally 136/200 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
