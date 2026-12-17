"""The cat's one-line resignation letter."""

from pathlib import Path

# Formal, final, and entirely about the sunbeam: some
# workplace changes cannot be absorbed.
FIRST_HALF = (
    "Effective today I quit; you vacuumed my favourite sunbeam's floor, "
)
SECOND_HALF = (
    "moved my chair, and called it 'tidying up.'"
)


def resignation() -> str:
    """Return the single resignation line."""
    return FIRST_HALF + SECOND_HALF


def main() -> None:
    """Write the line to /output/entry.txt, with no trailing newline."""
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    entry.write_text(resignation(), encoding="utf-8")


if __name__ == "__main__":
    main()
