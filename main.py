"""The One-Sentence Office Joke-Off (u-pucuys-the-one-sentence-office-joke-off-58c79c87).

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. Deterministic, no network, no input files.
"""

import os
from pathlib import Path

# Revised: three-beat escalation — each HR "fix" is more absurd than the
# last, and the punchline lands on the photo itself getting a performance
# review. Same dead-plant setup, sharper turn, stronger payoff.
JOKE = (
    "Our office plant died, so HR replaced it with a laminated photo of "
    "the plant, a watering schedule, and a performance review for the photo."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
