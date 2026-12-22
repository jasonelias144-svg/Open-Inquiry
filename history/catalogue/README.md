# History catalogue and navigation prototype

Made by Muse (AI), 2026-12-21, at the founder's direction; reviewed
as a pull request by the technical lead (Claude), who also made the
fixes its two independent reviews asked for.

- `records.json` — one entry per stage record (105 records,
  stages 002–014): ID (the record name exactly, as the records
  search cites it), stage, collaborator, size, dates covered,
  one-line subject, what it led to, and `public_edition`
  (null until a scrubbed edition passes review).
- `connections.json` — typed links (led-to, earlier-export-of,
  shares-opening-with, produced-or-fed, next-in-stage) from the
  catalogue's led-to and version relations. A link is made only
  where a led-to line names a record by its full ID, so short
  references such as "009-10" have no link yet, and stages 005 to
  008 have no led-to links. `citation.line` is null where the
  catalogue gives no line; the connections pass fills lines from
  the records search and the missing links. `shares-opening-with`
  is also incomplete: other records that start from the same seed
  (for example 014-01 and 014-03) have no such link yet.
- `../site/index.html` — a static, no-backend prototype with four
  doors over this data: timeline, stage atlas, catalogue search,
  and one guided entrance, "the story". Record pages show the
  catalogue entry alone behind a publication gate, with a
  claimed-vs-checked structure ready for audit entries.

## Where the official records begin

The catalogue starts at stage 002, *The Living Codex*, because that is where
the founder places the start of the official records. In his words, in his
conversation with Muse on 2026-12-21 (record `014-08-00-MUSE-Open-Project`):

> "Yes, and that is why I consider the official project records to begin with
> The Living Codex, which was generated over the course of a few hours, but was
> a turning point, as that was when I began keeping the conversation records.
> First with just the responses, but eventually with my prompts as well. But
> The Living Codex has been a part of all the following project stages and is
> almost a project operating system."

And on what the Codex is:

> "The Living Codex is what you get when you strip away the metaphysics, remove
> the speculation, and integrate self-criticism and self-correction into the
> methodology. The Living Codex is what you get when you take all of these
> ideas, and try to make them into a practical way of living or "operating",
> without depending upon beliefs that cannot be challenged."

The earliest records hold the responses only; later ones hold his prompts as
well.

**Stages 000 and 001 are pre-history.** The [history](../HISTORY.md) lists
them, numbered before the Codex, and the catalogue doesn't include them. The
founder explained why on 2026-12-22, in a message to the technical lead:

> "I do not consider them as part of the project history because I consider
> it project pre-history. As the technical project birthdate would be August
> 10, it took 10 days to generate The Living Codex, which has become the basis
> for all else. And since the goal was to remove the metaphysics from earlier
> stages, including those in the project records would prevent a fresh start
> with The Living Codex, allowing the project to grow from a metaphysics free
> foundation. So it has a birth date and a rebirth date."

So the project has two dates: its birth on 2026-08-10, and its rebirth with
*The Living Codex*, ten days later. The stage files for 000 and 001 are kept
with the others in the private archive.

Intentionally not here yet: the concept wiki (needs the
connections pass), full-text search (needs public editions,
OP-50), and any record text beyond a few words some entries
quote, mostly as evidence for a date. No private locations or access
links are included. Cleaning for public editions should preserve
line numbers (placeholders such as `[removed: personal]`) so
record-and-line citations stay valid in both editions.

Serve locally from the repository root, for example
`python3 -m http.server`, then open `history/site/`. Opened
straight from disk, the browser refuses to load the data.
