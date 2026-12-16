"""Exercise the three parsers on synthetic input without writing any records."""
import queries
import seams
import turns


def main():
    lines = ["::Where?", "", "", "At the pond.", "", "", "::When?", "", "", "At noon."]
    prompts = queries.queries(lines, [])
    assert not queries.check("demo", lines, prompts, set())
    assert [(r["first"], r["r0"]) for r in prompts] == [(1, 4), (7, 10)]

    replies = ["First answer.", "", "", "Another answer."]
    cuts = seams.find_seams(replies, 1, len(replies))
    assert cuts == [(2, 2, "blank2")]

    # The original transcript format started its marked section after a preamble.
    dialogue = [""] * (turns.FIRST_MARKED - 1)
    dialogue += ["🥷: Where?", "", "ChatGPT:", "At the pond.", "Grok:", "By the dock."]
    speakers = turns.turns(dialogue)
    assert [s["speaker"] for s in speakers] == ["founder", "ChatGPT", "Grok"]
    assert not turns.check(dialogue, speakers, "\n".join(dialogue).encode())
    print(f"{len(prompts)} prompts, {len(cuts)} candidate boundary, {len(speakers)} turns")


if __name__ == "__main__":
    main()
