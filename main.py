"""Write one original useless-invention pitch to entry.txt.

The pitch sells the BucketHat 3000, a hat that keeps rain off your head
by catching it in a bucket balanced on top, then politely emptying the
whole bucket down your neck every twelve seconds.

Deterministic: the same pitch, byte for byte, on every run. No randomness,
no network, no clock, no input files.
"""

import os

PITCH = (
    "Investors, meet the BucketHat 3000: it keeps the rain off your head "
    "by catching it in a bucket balanced on top, then politely empties "
    "the whole bucket down your neck every twelve seconds."
)


def main():
    # Fail fast if the pitch ever breaks the gate (1-200 characters).
    assert 1 <= len(PITCH) <= 200, f"pitch is {len(PITCH)} chars, gate needs 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
