import os

ENTRY = (
    'In 2030, kids will ask how grandma remembers birthdays '
    'without a subscription, and she will whisper, '
    '"We used to store people in our heads."'
)


def main():
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
