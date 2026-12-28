"""The Song on Repeat in Your Headphones the Longest: one line.

Push v3 after round2 1,571/2,716, final 29 Dec 16:00 WIB: Toto Africa paperwork fell flat; Rick Astley promise/delivered + rent-free fridge key is a tighter recognition joke.
"""

import os

TEXT = '"Never Gonna Give You Up" by Rick Astley — it promised, it delivered, and now it lives in my headphones rent-free with its own key to the fridge.'
# gate: one line, verified locally 145/200 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
