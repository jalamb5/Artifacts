# Surface: index (landing)

Scope: `/` — the artifact index at https://jalamb5.github.io/Artifacts/
Mode: Read

Handed to a visitor who was sent one link and wants to find that document, or to
browse. Success: they open the right document in one click, and they can tell
whose page this is without reading the footer.

Constraints: renders from `artifacts.json` at runtime; must work with zero
artifacts; must not restyle artifacts; static files only, no build, no CI.
Untouched: the artifact documents themselves, their URLs, and the manifest
schema.

## Direction contract

THESIS: The hub is a specimen sheet — a monumental title over a numbered, ruled
index whose rows read like a contents page, refusing the card-grid-with-
thumbnails that every artifact gallery ships.

OWN-WORLD: cream paper, olive ink, Fira Sans in one voice from 66px to 11px,
purple spent only on the number, the hovered title and the margin rule; the
component language is a three-column row on hairline rules — no boxes, no
shadows, no icons.

STORY: The visitor sees whose page this is, how many documents exist, and when
each was written; scans titles and one-line summaries; opens the document they
were sent for, or browses; leaves with a URL they can pass on.

FIRST VIEWPORT: "Artifacts" set at up to 120px in the top-left, one-sentence
standfirst beneath at 52ch, a colophon of tracked caps carrying name, count,
site and source, closed by a 2px ink rule; rows begin immediately below with
purple numbers 01, 02 addressing the date and title columns.

FORM: structure 4 of 7 grounded candidates (specimen index sheet), dealt by the
surface roll; `seed: none (unavailable)` — the surface-scope roll printed its key
and approved pool only.

FINISH: unreviewed and undocumented is unfinished; this build ends with the
finish review, the verdict, DESIGN.md, and every shipping raster carrying its
provenance.
