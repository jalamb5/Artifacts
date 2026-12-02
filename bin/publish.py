#!/usr/bin/env python3
"""Publish an HTML document into the artifact hub, or take one back out.

  python3 bin/publish.py talk.html --title "Talk notes" --summary "..." --tags work,research
  python3 bin/publish.py --unpublish talk
  python3 bin/publish.py --list
  python3 bin/publish.py --self-test

Publishing copies the file to artifacts/<slug>/index.html and writes the manifest
entry the landing page reads. Committing and pushing is left to you (or the skill).
"""

import argparse
import json
import re
import shutil
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://jalamb5.github.io/Artifacts"


def load(root):
    return json.loads((root / "artifacts.json").read_text())


def save(root, data):
    data["artifacts"].sort(key=lambda a: a["date"], reverse=True)
    (root / "artifacts.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "artifact"


def publish(root, src, title, summary="", tags=(), slug=None, published=None):
    src = Path(src).expanduser()
    if not src.is_file():
        sys.exit(f"publish: no such file: {src}")

    data = load(root)
    slug = slug or slugify(src.parent.name if src.name == "index.html" else src.stem)
    dest = root / "artifacts" / slug
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest / "index.html")

    entry = {
        "slug": slug,
        "title": title or src.stem,
        "date": published or date.today().isoformat(),
        "summary": summary,
        "tags": [t.strip() for t in tags if t.strip()],
    }
    data["artifacts"] = [a for a in data["artifacts"] if a["slug"] != slug] + [entry]
    save(root, data)
    return entry


def unpublish(root, slug):
    data = load(root)
    if not any(a["slug"] == slug for a in data["artifacts"]):
        sys.exit(f"unpublish: not in the manifest: {slug}")
    dest = root / "drafts" / slug
    dest.parent.mkdir(exist_ok=True)
    shutil.move(str(root / "artifacts" / slug), str(dest))
    data["artifacts"] = [a for a in data["artifacts"] if a["slug"] != slug]
    save(root, data)
    return dest


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "artifacts.json").write_text('{"artifacts": []}\n')
        doc = root / "Simple Doc!.html"
        doc.write_text("<!doctype html><title>t</title>")

        a = publish(root, doc, "Simple doc", "A summary", ("work", " ai "), published="2026-01-01")
        assert a["slug"] == "simple-doc", a["slug"]
        assert (root / "artifacts/simple-doc/index.html").is_file()
        assert a["tags"] == ["work", "ai"], a["tags"]

        b = publish(root, doc, "Newer doc", slug="newer", published="2026-02-02")
        assert [x["slug"] for x in load(root)["artifacts"]] == ["newer", "simple-doc"], "not newest-first"

        publish(root, doc, "Simple doc v2", slug="simple-doc", published="2026-01-01")
        assert len(load(root)["artifacts"]) == 2, "republish duplicated the entry"

        moved = unpublish(root, "simple-doc")
        assert (moved / "index.html").is_file() and not (root / "artifacts/simple-doc").exists()
    print("self-test: ok")


def main():
    p = argparse.ArgumentParser(description="Publish an HTML document into the artifact hub.")
    p.add_argument("file", nargs="?", help="the HTML file to publish")
    p.add_argument("--title")
    p.add_argument("--summary", default="")
    p.add_argument("--tags", default="")
    p.add_argument("--slug")
    p.add_argument("--date", dest="published")
    p.add_argument("--unpublish", metavar="SLUG")
    p.add_argument("--list", action="store_true")
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()

    if args.self_test:
        self_test()
        return
    if args.list:
        for a in load(ROOT)["artifacts"]:
            print(f'{a["date"]}  {a["slug"]:<28} {BASE}/artifacts/{a["slug"]}/  {a["title"]}')
        return
    if args.unpublish:
        print(f"moved to {unpublish(ROOT, args.unpublish)}/")
        return
    if not args.file:
        p.error("give a file to publish, or --list / --unpublish")

    entry = publish(ROOT, args.file, args.title, args.summary, args.tags.split(","), args.slug, args.published)
    print(f'{entry["slug"]}: {BASE}/artifacts/{entry["slug"]}/')


if __name__ == "__main__":
    main()
