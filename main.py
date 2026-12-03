"""One-line answer: is all water the same?"""

import os

LINE = (
    "Tidak: air nira yang sama pagi manis diminum anak, "
    "siang berbuih sendiri, malam jadi tuak yang bikin bapaknya joget."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
