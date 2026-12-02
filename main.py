"""The Microwave's Best Excuse — entry program.

Writes a single one-line excuse from the microwave (<=280 characters)
to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``. Deterministic: the same line is
written on every run. Only the Python standard library is used, and
the program writes only into the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (falling back to /output).
"""

import os

LINE = (
    "I spun the plate for two full minutes \u2014 the heat was the food's "
    "job, and it never showed up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

