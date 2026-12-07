from pathlib import Path

ENTRY = "My AI rewrote the error message with empathy: 'We lost your file, and we're holding space for it.'"

def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
