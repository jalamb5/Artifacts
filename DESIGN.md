# Design

## World

Justin's personal identity, applied as a specimen sheet: a monumental sans title,
strict margin numbering, hairline rules, and one purple that marks what is
active. The page is an index of documents, so the world owns the frame — title,
rules, numbering, states — and stays out of the artifacts themselves, which are
served untouched.

Ground and type come from justinlamb.org, so a link from the portfolio to the hub
feels like the same hand. Calm, untrendy, editorial; no cards, no glass, no
gradient.

## Tokens

Colors
- `--paper`  #F7F7F2  page ground (warm off-white, not cream-yellow)
- `--ink`    #37392E  body and headings (10.9:1 on paper)
- `--muted`  #5F6154  secondary text, meta, summaries (5.1:1)
- `--purple` #7763B2  rules, focus rings, hover accent (4.6:1 — never for small text)
- `--purple-text` #5E489B  numbers, links, hovered titles (6.8:1)
- `--sage`   #679289  tags only; text uses #4F6F68 (5.1:1)
- `--rule`   rgba(55,57,46,.16)   row separators
- `--rule-strong` rgba(55,57,46,.55)  column header rule
- `--tint`   rgba(119,99,178,.07)  row hover ground

Type — Fira Sans (Google Fonts), system-ui fallback
- h1: clamp(3.2rem, 12vw, 7.5rem) / 800 / -0.045em / 0.86
- title: clamp(1.3rem, 2.4vw, 1.6rem) / 600 / -0.015em / 1.2
- summary: 0.95rem / 400 / 1.5, max 62ch, colour `--muted`
- meta + column heads: 0.66–0.78rem / 500 / 0.12–0.2em tracking / uppercase
- body: 17px / 1.55; tabular numerals everywhere

Space
- page: max-width 1080px, `--gutter` clamp(1.25rem, 5vw, 3.5rem)
- rows: 1.5rem / 1.55rem padding, 1px rule between
- masthead closes on a 2px ink rule; the sheet closes on a 2px ink rule
- one rhythm: more space above a group than below it

Grid
- desktop row: 3rem number · 6.5rem date · fluid document · 1.6rem arrow
- ≤640px: two lines — number + date, then title over full width

## Components

- **Masthead** — h1, one-sentence standfirst (max 52ch), colophon line of
  tracked-caps meta: name · count · site · source.
- **Column head** — No. / Date / Document; hidden on mobile and when the index
  is empty or unavailable.
- **Row** — one link wrapping number, `<time>`, title, summary, tags. Signature:
  a 2px purple margin rule draws down from the top of the hovered or focused
  row, the ground tints, the title goes purple, the arrow lifts 2px.
- **Tags** — tracked caps, sage, separated by hairline middots.
- **States** — empty ("Nothing published yet.") and failed ("The index didn't
  load.") share the `.empty` block: bold lead-in, one quiet sentence, a real
  link. `<noscript>` says the index needs JS and points at artifacts.json.
- **Footer** — two tracked-caps lines, hairline top rule.

## Motion

One arrival: rows rise 6px and fade over 380ms with a 45ms stagger, then stay
still. Hover transitions 140–180ms. All of it inside
`@media (prefers-reduced-motion: no-preference)`.

## Rules

- Purple never carries body text; `--purple-text` is the readable variant.
- No card shells, shadows, icons, or borders around rows — rules only.
- The index never wraps or restyles an artifact; artifacts are whole documents.
- Keep the page useful with zero artifacts: the empty state is a real state, not
  a fallback.
- Dates are always `<time datetime>` in ISO form, displayed en-GB ("28 Nov 2026").
