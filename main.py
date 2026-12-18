"""A cat's out-of-office auto-reply while its human is on vacation:
urgent matters get knocked off the counter first.
"""

import os

LINE = (
    "Out of office: my human is on vacation, so all urgent matters "
    "will be knocked off the counter and reviewed when I feel like it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one short line, in the cat's own voice


if __name__ == "__main__":
    main()
