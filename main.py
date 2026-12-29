"""One-sentence excuse from an umbrella that broke in the rain."""

ENTRY = (
    "I didn't break, I resigned effective immediately — after three years of "
    "unpaid storm overtime, HR admitted getting rained on wasn't in my contract."
)

assert len(ENTRY) <= 200


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        print(ENTRY)


if __name__ == "__main__":
    main()
