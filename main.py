import os

LINE = "I'm at 3% because you passed three chargers to rewatch a stranger pressure-washing a driveway."


def main():
    assert 1 <= len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
