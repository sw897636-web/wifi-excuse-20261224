"""make.fun entry: the funniest one-line excuse a Wi-Fi router
gives for dropping your call (at most 160 characters)."""

import os
from pathlib import Path

LINE = (
    "Your IP lease expired mid-sentence, so I evicted the call "
    "— no grace period, no forwarding address."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE == LINE.strip() and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
