"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

EXCUSE = (
    "I saw you waving — I panicked, because the lady with the shopping "
    "trolley had just rung my bell for the third time, my timetable was "
    "four minutes red, and stopping to apologise would have cost my "
    "engine the only warm minute it gets all morning."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
