import os

LINE = "Mommy, I can't sleep yet, I'm the night guard — my stuffed animals elected me!"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
