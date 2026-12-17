# A midnight text from the pillow that has seen everything.
import os

TEXT = (
    "Midnight. You've flipped me four times, cried twice, checked your "
    "ex once. I hold your head, not your secrets \u2014 I'm keeping both."
)


def deliver():
    assert len(TEXT) <= 140 and TEXT.endswith("."), "cap 140, must end with a period"
    target_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)
        fh.write("\n")


deliver()
