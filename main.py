import os

ENTRY = 'In 2030, robot baristas will remember my exact order and my birthday, then still write "Brain" on the cup.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
