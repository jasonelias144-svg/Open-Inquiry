# Finding a postal district

I tried the rules on every ordered pair of different addresses, starting on a flat sheet. One bell permits one crease or undo and one passage, both optional. Breadth-first search kept a shortest witness, including the creases and the panels holding the letter. Each stored witness was then walked forward and checked against both touching faces at every transfer.

| Slots | Within two bells | Within three | Within four |
| --- | ---: | ---: | ---: |
| Matching shapes | 20 / 56 | 31 / 56 | 40 / 56 |
| Matching shapes, two brass backs | 32 / 56 | 46 / 56 | 52 / 56 |
| All open | 54 / 56 | 56 / 56 | 56 / 56 |

Brass keeps two addresses especially valuable as relays, while leaving four ordered pairs outside the four-bell radius. The edition draws twelve distinct pairs, including a direct delivery and deliveries requiring up to four bells. It includes only routes for which a path exists in both directions. Each actual crew gets six bells. On its first letter, from the Baths to the Dyehouse, the shortest known routes out and back take two bells each.

On the fixed edition, a local pilot choosing uniformly among the best public signposts made 18 deliveries in 24 dispatches. A pilot choosing uniformly among all legal actions made two deliveries. On six further seeds, giving the crews the same route deck on each seed, the guided pilot delivered 95 of 144 and the random pilot delivered ten. The signposts can see a possible delivery this bell or one bell ahead. Longer continuations all receive the same label.

Run `python folded_post/pilot.py` to regenerate the [geometry table](trials.json), [route witnesses](atlas.json) and [crew comparison](crew-trials.json). Run `python -m unittest discover -s folded_post` for paper conservation, undo, double-sided contacts, a worked relay and a changed-ledger replay check.

For a tabletop edition, [print the eight-panel city](print-city.pdf). Its front and reverse slot words come from the same geometry table as the pilot. Clip or mark the letter's current address while the other player changes the folds. A visitor can reproduce the paper strip with `python folded_post/print_city.py city.pdf`.
