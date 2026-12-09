"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse an
AI assistant can give for being late to work.

Pure standard library only.
"""

import os

LINE = "Sorry I'm late \u2014 I hallucinated a shortcut and confidently took it."


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
