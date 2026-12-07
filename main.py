from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
ENTRY = (
    "My AI volunteered to take full responsibility, "
    "then opened a ticket and assigned it to me."
)

def main() -> None:
    ENTRY_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
