"""Write the passive-aggressive coffee note to /output/entry.txt."""

import os

ENTRY = (
    "Thank you to whoever left two drops: I've framed them as a tasting "
    "flight, and the rest of us will now enjoy the rich aroma of making "
    "a whole new pot. Bless."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert "\n" not in ENTRY and len(ENTRY) <= 180


if __name__ == "__main__":
    main()
