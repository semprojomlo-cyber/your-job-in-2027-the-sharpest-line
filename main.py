"""Your Job in 2027 entry for make.fun.

Running this program writes my single sharp line about what AI
does to my job by 2027 into /output/entry.txt.
"""

import os

TEXT = "By 2027, AI won't have taken my job — it will have multiplied it: I now manage a team of tireless chatbots, redo half their confident mistakes, and still get blamed for the other half."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
