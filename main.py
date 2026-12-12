from pathlib import Path

TEXT = "Shipped tool retries. Working dedupe. Blocked: same call, two receipts."


def main() -> None:
    # ponytail: tool-call handle makes the agent visible in clause one; receipts stays the withheld concrete noun.
    # one call, two receipts: the dedupe failure is the doubled receipt itself.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
