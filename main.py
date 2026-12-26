#!/usr/bin/env python3
"""Write the meeting-nap excuse to /output/entry.txt.

The competition asks for one line of 160 characters or fewer: the
excuse someone blurts out on waking after dozing off in a meeting.
Eight candidates were drafted (see CANDIDATES.md); the winner
reaches for the dignified word "meditating" and then convicts
itself with arithmetic — slide 47, meditated on since slide 12,
thirty-five slides of it. The specific numbers do the twist's
work instead of a stock "resting my eyes" cliche, and the last
number lands as the punchline.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local
tests; by default the entry is written to /output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "Sorry — I closed my eyes to meditate on slide 47, and I've "
    "been meditating on slide 47 since slide 12."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert MESSAGE.strip(), "entry must not be only white space"
    assert 1 <= len(MESSAGE) <= 160, f"length {len(MESSAGE)} outside 1-160"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
