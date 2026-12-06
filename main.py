"""One-line entry for the make.fun bounty "Your Job in 2027: The Sharpest Line".

Running this program writes the entry - a single line about what AI
does to a job by 2027 - to /output/entry.txt.
"""

from pathlib import Path

LINE = "By 2027 my job won't be replaced by AI — it'll be supervising ten AIs, apologizing for their hallucinations, and calling it 'prompt leadership' in performance reviews."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
