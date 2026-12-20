"""Forgot Birthday Excuse: writes one funny line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I'm so sorry — I remembered your birthday at 3 a.m., felt extremely proud of myself "
    "for remembering, and went back to sleep like the job was done."
)
MAX_CHARS = 200


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        probe = default / ".write-test"
        probe.touch()
        probe.unlink()
        return default
    except OSError:
        return Path("./output")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, limit {MAX_CHARS}"
    assert "\n" not in LINE, "entry must be a single line"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
