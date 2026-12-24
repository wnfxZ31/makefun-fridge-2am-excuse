"""The 2 AM fridge excuse, in the fridge's own voice.
Gates: UTF-8 text, 1-100 characters, one line, under 15 words."""

import os
from pathlib import Path

MAX_WORDS_EXCLUSIVE = 15  # gate is strictly under 15 words, not at most 15
LINE = "I sent three low-snack alerts. You muted me like a group chat."


def main() -> None:
    words = LINE.split()
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 100, f"gate: 1-100 chars, got {len(LINE)}"
    assert len(words) < 15, f"gate: under 15 words, got {len(words)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)} words={len(words)} gates=1-100chars,<15words OK")


if __name__ == "__main__":
    main()
