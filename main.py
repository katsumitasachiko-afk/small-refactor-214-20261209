from pathlib import Path


def main() -> None:
    line_path = Path(__file__).resolve().with_name("line.txt")
    text = line_path.read_bytes().decode("utf-8")

    if not 1 <= len(text) <= 140:
        raise ValueError("line.txt must contain between 1 and 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("line.txt must contain exactly one line without a newline")
    if not text.strip():
        raise ValueError("line.txt must not be blank")

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(text.encode("utf-8"))
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
