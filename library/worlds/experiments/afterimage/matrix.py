"""Check the eight counterbalanced desk layouts."""
from collections import Counter
from pathlib import Path
import json
from library import PATRONS


def design(plans):
    patron_positions = Counter()
    book_positions = Counter()
    patron_books = Counter()
    matches = 0
    for plan in plans:
        for i, patron in enumerate(PATRONS):
            book = plan["requests"][patron]
            pos = plan["return_order"].index(book)
            patron_positions[patron, pos] += 1
            book_positions[book, pos] += 1
            patron_books[patron, book] += 1
            matches += pos == i
    if (
        len(patron_positions) != 12
        or set(patron_positions.values()) != {2}
        or len(book_positions) != 16
        or len(patron_books) != 12
        or set(patron_books.values()) != {2}
    ):
        raise ValueError("The matrix does not balance books and patrons")
    return matches


if __name__ == "__main__":
    plans = json.loads(Path(__file__).with_name("layouts.json").read_text())
    print("Positional matches:", design(plans))
