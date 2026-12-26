"""Write the passive-aggressive coffee-machine note to /output/entry.txt."""

import os

THANKS = "Thank you for leaving two drops:"
PROOF = "just enough coffee to prove the pot works,"
STING = "and just little enough to make the next person do your job."
LINE = f"{THANKS} {PROOF} {STING}"


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)


if __name__ == "__main__":
    main()
