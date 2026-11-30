"""The Funniest Deadline Excuse — a one-liner entry for make.fun.

Writes a single original deadline excuse to /output/entry.txt.
Deterministic: fixed string, no randomness, no network, no clock.
"""

import os

EXCUSE = (
    "I missed the deadline because my Wi-Fi died, "
    "my laptop updated itself, and my dog ate the backup "
    "— all in the same afternoon."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
