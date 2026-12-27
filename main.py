"""Song on repeat one line: Mr. Brightside opening riff, jealousy rhyming its way out."""

import os

TEXT = '"Mr. Brightside" — years of replay for that opening riff, which keeps promising this time the jealousy will rhyme its way out.'
# gate: <=200, song title plus replay moment, riff promise punch last; verified locally 126/200


def main() -> None:
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
