"""One-Liner Laughs entry: writes the joke to /output/entry.txt."""
import os

LINE = 'My houseplant has watched me kill three succulents and now sleeps with one leaf open.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
