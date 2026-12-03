"""Write a house cat's one-star review of its human's home office."""

from pathlib import Path


REVIEW = "One star. The chair is mine, the laptop is warm, the human is in the way. I sat on his face during a call. Promoted."


def validate_entry(entry: str) -> None:
    """Reject entries that do not satisfy the text gate."""
    if not isinstance(entry, str):
        raise TypeError("Entry must be a string.")
    entry.encode("utf-8", errors="strict")
    if not entry.strip():
        raise ValueError("Entry must not be blank.")
    if not 1 <= len(entry) <= 130:
        raise ValueError("Entry must contain 1 to 130 characters.")


def main() -> None:
    validate_entry(REVIEW)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(REVIEW.encode("utf-8"))
    print(f"{len(REVIEW)} characters")


if __name__ == "__main__":
    main()
