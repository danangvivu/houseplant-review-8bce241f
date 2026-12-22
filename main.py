from pathlib import Path

LINE = (
    "Ben, 1/5: you told your mum you'd 'kept me thriving for a year' "
    "on 6 waterings. I have 3 leaves left, and you spent Sunday "
    "gluing the fourth back on before her visit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be one line of 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
