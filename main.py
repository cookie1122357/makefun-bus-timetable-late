import os

LINE = (
    "Running about 10 minutes late—my bus and I have different "
    "interpretations of the timetable. See you soon."
)
LIMIT = 140


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
