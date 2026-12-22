"""Write the houseplant performance review bounty entry to entry.txt."""

import os

DEFAULT_OUT_DIR = "/output"
OUT_DIR = os.environ.get("ENTRY_OUT_DIR", DEFAULT_OUT_DIR)
ENTRY_TEXT = (
    "Annual review: watering inconsistent, light adequate. "
    "Employee has been absent since Tuesday, so I am growing toward the window instead."
)


def validate_entry(text: str) -> None:
    """Validate that text is a single line of 1 to 200 characters."""
    if not (1 <= len(text) <= 200):
        raise ValueError("Entry text must be 1 to 200 characters.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line.")


def build_output_path(out_dir: str) -> str:
    """Return the full path for entry.txt inside out_dir."""
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    """Write the single-line entry text to entry.txt without a trailing newline."""
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUT_DIR, exist_ok=True)
    entry_path = build_output_path(OUT_DIR)
    # Write UTF-8 bytes directly so no trailing newline or platform translation occurs.
    with open(entry_path, "w", encoding="utf-8", newline="") as file:
        file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
