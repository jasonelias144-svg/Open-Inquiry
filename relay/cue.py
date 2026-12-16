"""Test a substitute player's cue rule. No actual musicians are measured."""
from random import Random


def check(bells):
    deck = ["bell"] * bells + ["drum"] * (20 - bells)
    Random(20261216).shuffle(deck)
    signals = [card == "bell" for card in deck]

    def hits(cues):
        notes = ("bell" if lit else "drum" for lit in cues)
        return sum(note == card for note, card in zip(notes, deck, strict=True))

    return hits(signals), hits([False] * len(deck)), hits(not lit for lit in signals)


if __name__ == "__main__":
    for bells, expected in [(10, (20, 10, 0)), (1, (20, 19, 0))]:
        actual = check(bells)
        if actual != expected:
            raise SystemExit(f"Unexpected result for {bells} bells: {actual}")
        print(bells, "bell cards", *actual)
