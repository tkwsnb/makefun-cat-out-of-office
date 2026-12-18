from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
STATUS_CLAUSE = "Out of office: my human is on vacation, so I am in charge;"
POLICY_CLAUSE = "urgent matters will be reviewed after my nap, non-urgent ones knocked off the counter."
ENTRY_TEXT = " ".join((STATUS_CLAUSE, POLICY_CLAUSE))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
