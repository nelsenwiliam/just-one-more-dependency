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


def check(line: str) -> str:
    """Hold the line to the gate: one line, 1-200 chars, not only space."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
