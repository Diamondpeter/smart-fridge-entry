# What Your Smart Fridge Judges You For at 2 AM
# One family-friendly sentence: the fridge's message to the family
# group chat after the fourth door opening of the night.
# The joke: two minutes between visits, and the food has noticed.
import os

LINE = (
    "Fourth visit at 2 AM: nothing new has appeared since 1:58, "
    "but the cheese sends its regards and asks you to stop checking."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
