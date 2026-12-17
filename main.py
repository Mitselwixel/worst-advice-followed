"""Write the single entry line to entry.txt in the output directory."""

import os

LINE = (
    "'Bury cash where nobody looks,' Grandma said; I chose the compost, "
    "and my $6,000 savings now fertilize tomatoes I can't afford to eat."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
