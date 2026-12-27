import os

LINE = (
    "Marcus made you ringmaster at Priya's circus after the 6:30"
    " beep, forty clowns bowed, and you're on the marquee."
)


def main():
    # Bounty gate: UTF-8, one line, 1-160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
