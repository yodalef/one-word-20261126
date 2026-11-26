LINE = "petrichor"


def validated_line() -> str:
    line = LINE.strip()
    assert " " not in line and "\n" not in line and "\r" not in line, "entry must be exactly one word"
    assert 1 <= len(line) <= 24, f"the word must be 1-24 characters, got {len(line)}"
    return line


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_line() + "\n")
    print(validated_line())


if __name__ == "__main__":
    main()
