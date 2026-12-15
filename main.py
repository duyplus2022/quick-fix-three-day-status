"""Write the one-line status entry for the Quick Fix, Three Days Later bounty.

The program is deterministic: it always writes the same status line to
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR.
"""

import os

def build_entry() -> str:
    """Return the status line: cheerful, specific, and one line long."""
    return (
        "Great news: my 5-minute quick fix shipped! Three days and "
        "4,812 lines later I deleted the feature it was fixing, and "
        "the button now works flawlessly - zero bug reports since, "
        "possibly because there is no button."
    )


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = build_entry().strip()
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
