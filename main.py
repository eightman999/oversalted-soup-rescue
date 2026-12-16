import os
from pathlib import Path

LINE = (
    "1) Scoop out and set aside 2 cups of the salty soup. "
    "2) Add 3 cups of water, 2 peeled potatoes in chunks and a chopped onion. "
    "3) Simmer 12 minutes and taste. "
    "4) Stir in 1 teaspoon of sugar and a splash of vinegar. "
    "5) If still salty, swirl in half a cup of milk and warm gently. "
    "Why it works: more liquid spreads the same salt thinner, "
    "and acid and sweetness make the rest taste milder."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
