import os
from pathlib import Path

LINE = (
    "1) Ladle out and set aside 2 cups of the salty soup. "
    "2) Add 3 cups of plain water, 2 peeled potatoes cut in chunks and "
    "1 cup of chopped carrots or cabbage. "
    "3) Simmer 12 minutes, then taste: the salt is now spread across far "
    "more soup. "
    "4) Stir in 1 teaspoon of sugar and 1 tablespoon of vinegar or lemon "
    "juice to balance what saltiness you still notice. "
    "5) If it is still sharp, swirl in 1/2 cup of milk or cream and warm "
    "2 minutes without boiling. "
    "Why it works: dilution lowers the salt in every spoonful, and acid "
    "plus a little sweetness make the remainder taste milder."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
