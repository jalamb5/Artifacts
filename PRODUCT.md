# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

delegated: static HTML/CSS/JS served straight from the repo root by GitHub Pages — no build step, no framework, no CI, because the whole system has to stay maintainable by Justin without a toolchain.

## Users

Justin, publishing finished HTML documents during work with Hermes, and the people he sends them to: colleagues, recruiters, collaborators, friends. Visitors arrive from a link they were given and want to open the right document quickly.

## Product Purpose

A personal artifact hub: one landing page that lists every published HTML document, and a stable, shareable URL per document. Success is that publishing a new artifact is a two-minute mechanical job, and a link once shared never breaks.

## Positioning

No third-party artifact service, no login, no database: Git is the archive and GitHub Pages is the host, so the files, their history, and their URLs are Justin's own.

## Operating Context

Artifacts are authored in Hermes sessions as single self-contained HTML files (inline CSS and JS), the way Claude artifacts work. Publishing happens from the local repo at ~/repos/Artifacts by committing to main; GitHub Pages rebuilds on push.

## Capabilities and Constraints

- Landing page at the repo root lists published artifacts newest first.
- Each artifact lives in its own directory (artifacts/<slug>/) so a document may add its own images or assets beside index.html.
- artifacts.json is the single manifest the landing page reads; no build step generates it.
- Drafts live in drafts/ and are git-ignored; publishing means moving the file into artifacts/ and adding a manifest entry.
- Site URL: https://jalamb5.github.io/Artifacts/
- GitHub Pages is publicly readable; anything committed is public. Unpublished work must stay out of the repo.

## Brand Commitments

Justin's existing personal identity, used on justinlamb.org: Fira Sans, jl-purple #7763b2, off-white #F7F7F2, olive-ink #37392E, sage #679289. Voice is plain, unshowy, first-person, no hype.

## Evidence on Hand

No artifacts exist yet; the landing page must hold up with zero entries. Real documents arrive as the work produces them — nothing may be fabricated to fill the index.

## Product Principles

1. The URL is the product: a link, once sent, keeps working.
2. Zero machinery: files, a manifest, a push. Nothing that can rot.
3. One page, one job — help a visitor find the document they were sent for.
4. Quiet by default; the artifacts carry the colour, not the chrome.

## Accessibility & Inclusion

Readable at 200% zoom, keyboard-navigable index, visible focus, respects reduced motion, correct landmarks and headings.
