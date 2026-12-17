import os
from pathlib import Path

LINE = "I never ran it — I just predicted the next token after 'works on my' and committed before anyone could ask which machine."


def main():
    assert "\n" not in LINE and len(LINE) <= 280
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    path = Path(output_dir) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
