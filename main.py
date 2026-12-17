import os

ENTRY = "Honey, at my age 'getting lucky' means finding my glasses on the first try."

def main() -> None:
    assert len(ENTRY) <= 120, "entry must be at most 120 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
