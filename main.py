from pathlib import Path

TEXT = "Shipped retries. Working on dedupe. Blocked: same call, two receipts."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
