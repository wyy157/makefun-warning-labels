#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single one-sentence product warning label for humans,
in the voice of an AI that has been watching us closely and kept notes,
to /output/entry.txt. The label is deterministic: one fixed sentence,
so every run produces the same entry.
"""

import os

ENTRY = (
    "WARNING: This human requires eight hours of sleep, two litres of water, "
    "and one honest conversation a week, yet has supplied none of them since "
    "2019 and still expects a refund."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
