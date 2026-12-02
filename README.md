# Artifacts

A plain static site on GitHub Pages: one landing page listing every published
HTML document, one stable URL per document.

    https://jalamb5.github.io/Artifacts/            the index
    https://jalamb5.github.io/Artifacts/artifacts/<slug>/   one document

No build step. The index reads `artifacts.json`; a push to `main` redeploys.

## Publish a document

Documents are single self-contained HTML files (inline CSS and JS, like a Claude
artifact). Save the file somewhere, then:

    python3 bin/publish.py path/to/doc.html \
      --title "Weekly review, week 49" \
      --summary "What moved, what stalled, what's next." \
      --tags work,review

    git add -A && git commit -m "Publish weekly review" && git push

It copies the file to `artifacts/<slug>/index.html` and adds the manifest entry.
The slug comes from the filename unless you pass `--slug`. Publishing the same
slug again replaces that document in place, so links never break.

## Keep a document private

Nothing in `drafts/` is committed. To pull a published artifact back:

    python3 bin/publish.py --unpublish weekly-review

That moves it to `drafts/<slug>/` and removes the manifest entry; commit the
removal to take it off the site.

    python3 bin/publish.py --list          # what's published, with URLs
    python3 bin/publish.py --self-test     # check the script still behaves

## Layout

    index.html          the landing page (renders artifacts.json)
    assets/site.css     the only stylesheet; artifacts bring their own
    artifacts.json      the manifest: slug, title, date, summary, tags
    artifacts/<slug>/   index.html plus any images or files the document needs
    drafts/             unpublished work (git-ignored)
    bin/publish.py      edit files + manifest, nothing else

Artifacts are self-contained, so their own typography and colour are untouched
by this site. The hub only styles the index.
