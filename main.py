"""One-line world prediction for 2030, written to /output/entry.txt.

The mechanism is a witness object reporting a timestamped secret:
by 2030 the toothbrush snitches on the 11:47 p.m. gummy bears to
the dentist before its owner can lie about flossing. One scene, a
named recipient, a causal clock time, and the sting lands on the
last word. 108 of at most 180 characters.
"""

import os

ENTRY = (
    "By 2030, my toothbrush will report the 11:47 p.m. gummy bears "
    "to my dentist before I can lie about flossing."
)


def main():
    # Hard gate from the kit: 1..180 UTF-8 characters, checked before writing.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
