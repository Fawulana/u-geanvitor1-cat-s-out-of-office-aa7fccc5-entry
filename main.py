"""Cat's Out-of-Office: write one deadpan auto-reply line.

The joke is a chain of feline priorities: the owner is demoted to
"my human", the cat has promoted itself to management, a partly
visible food bowl counts as an emergency, and incoming mail gets
the classic cat treatment -- sat on. Deterministic, offline, and
stdlib-only; no environment, network, or model calls.
"""

import os

LINE = (
    "My human is on vacation and left me in charge. I can see the "
    "bottom of my food bowl, so this is an emergency: your email "
    "will be sat on until someone refills it."
)


def main():
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
