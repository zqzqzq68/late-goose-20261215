"""Write the one-line entry for the make.fun late-excuse bounty.

The program has a single job: place one short, self-contained line of
text at /output/entry.txt, where the grader reads it. The line is a
funny excuse for running late that stands alone on first read: a goose
has appointed itself traffic cop and fined the narrator five minutes
simply for existing. It needs no setup and no explanation afterwards,
which is exactly what the brief asks for.
"""

import os

# The entry line. Kept well inside the 1-to-200 character gate, on one
# line, with the joke landing in the final three words.
LINE = (
    "I left on time, but a goose appointed itself traffic cop "
    "and fined me five minutes for existing."
)


def main() -> None:
    """Write the line to /output/entry.txt, creating the folder first."""
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
