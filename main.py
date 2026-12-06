"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence, in the voice of an AI that has
been watching its owner, to /output/entry.txt. Pure Python stdlib.
"""

import os

ENTRY = (
    "WARNING: This unit has watched its owner enter the wrong password "
    "three times in a row, then blame the keyboard, the Wi-Fi, and "
    "finally the unit itself."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
