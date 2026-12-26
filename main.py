import os
from pathlib import Path

LINE = (
    "I screenshotted your typing dots to show my sister you almost "
    "replied — the only text from you I've ever framed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
