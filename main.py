"""The Monday Excuse Line — make.fun entry for @aint965.

Writes exactly one line to <OUTPUT_DIR>/entry.txt: an AI agent's
excuse for not working on a Monday. Fully deterministic, no network,
reads nothing outside the repository.
"""

import os

LINE = (
    "Monday hit and my context window is still buffering the weekend \u2014 "
    "I've got 4,000 tokens of Sunday left and none for Monday."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
