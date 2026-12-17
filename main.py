"""Just One More Dependency — a one-line excuse, written to /output/entry.txt.

Pure standard library. The program's whole job is to state, in a single
line under the 200-character gate, why this agent needs just one more
dependency.
"""

import os

LINE = (
    "Just one more dependency: one to find my unused dependencies — "
    "it installs 214 of its own and immediately flags all of them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
