"""One-line excuse a sleepy person gives an alarm for five more minutes."""
from pathlib import Path

EXCUSE = (
    "Please, five more minutes — get me up now and you'll have to watch me "
    "pour coffee on my cereal and call it breakfast soup."
)

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
