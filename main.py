from pathlib import Path


def main():
    entry = Path(__file__).with_name("ENTRY.txt").read_text(encoding="utf-8").strip()
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path(__file__).with_name("output")
        output_dir.mkdir(exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
