"""Write one oversleeping excuse to /output/entry.txt.

The joke: the speaker was ready, but their reflection was not, and
nobody wants to arrive at work without themselves.
"""

import os

EXCUSE = (
    "Sorry I'm late: my reflection overslept until 9:40, "
    "and I wasn't about to show up to work without myself."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
