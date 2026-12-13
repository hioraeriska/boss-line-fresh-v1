import os
from pathlib import Path

LINE = (
    "Congrats on my idea in the all-hands \u2014 next time steal the slides "
    "too, so you can answer the second question."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "gate: one line of 1 to 200 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
