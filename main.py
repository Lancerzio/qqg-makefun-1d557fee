from pathlib import Path

JOKE = "My AI rewrote the error message with empathy: 'We lost your file, and we're holding space for it.'"

if __name__ == "__main__":
    Path("/output/entry.txt").write_text(JOKE, encoding="utf-8")
