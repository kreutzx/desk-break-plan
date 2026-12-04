"""Seven-Day Desk-Break Plan — make.fun entry generator.

Writes the entry text (plus a trailing newline) as UTF-8 to
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR
(default /output). One safe, equipment-free routine per day,
each under five minutes.
"""

import os
from pathlib import Path

ENTRY_TEXT = """MON — Neck release: ear to shoulder, 20 s per side ×2, shoulders dropped; stop if dizzy. TUE — Eye rest: 20-20-20 — look 20 ft away for 20 s, blink 20 times, palm-cover 30 s. WED — Posture reset: sit tall, 10 chin tucks, 10 shoulder-blade squeezes held 3 s each. THU — Standing mobility: 8 gentle hip circles per side, 12 calf raises holding the desk edge. FRI — Breathing reset: box breathing 4-4-4-4, 4 rounds, seated, jaw unclenched. SAT — Wrists: prayer stretch 20 s, reverse prayer 20 s, 10 wrist circles each way. SUN — Greatest hits: 1 minute each of your five weekday favourites. Every day stays pain-free and under 5 minutes, no equipment, chair parked."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
