#!/usr/bin/env python3
"""
build_search.py
Builds the search files that let an app find the right passage of the wiki, not just the right page.

    python3 .github/scripts/build_search.py --prev _prev --out _out

Every page is cut into sections at its "##" and "###" headings. Each section gets a "meaning
fingerprint" (an embedding, from mistral-embed), so a question can be compared with every section.
The official figures in data/figures/ get one each too.

--prev is the last build (the search-data branch). Sections that have not changed keep their
fingerprint, so a normal run only pays for what is new. Nothing is written if nothing changed.

Writes to --out:
  manifest.json                          version, content (same text, same value), counts, and size + SHA-256 of each file
  <version>/sections.json                [{id, slug, title, path, heading, text}]
  <version>/bm25.json                    keyword index: {avgdl, doclen, postings}
  <version>/emb-mistral-embed.f32        float32, one row of 1,024 per section, length 1
  <version>/official-figures.json        copy of data/figures/official-figures.json
  <version>/emb-official.f32             one row per figure
  <version>/meta.json                    when it was built, pages, sections

Every build has its own version, so a file's address never changes meaning and caches are safe.
Needs MISTRAL_API_KEY. The section and keyword rules must match api-proxy.php in the Environmentle app.
"""
import argparse
import hashlib
import json
import math
import os
import re
import struct
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_snippets import build_snippets  # noqa: E402  (the same list of pages as wiki-snippets.json)

ROOT = Path(__file__).parent.parent.parent
MODEL = "mistral-embed"
DIMS = 1024
ROW = DIMS * 4
MIN_SECTION = 250     # characters; shorter sections join the next one
MAX_SECTION = 2500    # characters; longer ones are cut at paragraph breaks
MAX_LOSS = 0.05       # stop if more than this share of sections vanished: something is wrong

STOP = set("""a an and are as at be but by can do does for from has have how i if in into is it its
of on or our so than that the their them there these they this to was we were what when where which
who why will with would you your about also been more most much many some such only other over very
just like get got really actually""".split())


def tokens(text):
    out = []
    for t in re.findall(r"[a-z0-9]+", text.lower()):
        if len(t) < 2 or t in STOP:
            continue
        if len(t) > 3 and t.endswith("s") and not t.endswith("ss"):
            t = t[:-1]                      # tyres -> tyre, emissions -> emission
        out.append(t)
    return out


def clean(md):
    """Drop front matter, comments and trailing #tags."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    md = re.sub(r"(?m)(\s#[A-Za-z][\w-]*)+\s*$", "", md)
    md = re.sub(r"(?m)^\s*(?:#[A-Za-z][\w-]*\s*)+$", "", md)
    return re.sub(r"\n{3,}", "\n\n", md).strip()


def split_sections(md):
    raw = []
    for p in re.split(r"(?m)^(?=#{2,3} )", md):
        p = p.strip()
        if p:
            m = re.match(r"#{2,3} (.*)", p)
            raw.append([m.group(1).strip() if m else "", p])
    merged = []
    for head, text in raw:
        if merged and len(merged[-1][1]) < MIN_SECTION:
            merged[-1] = [merged[-1][0] or head, merged[-1][1] + "\n\n" + text]
        else:
            merged.append([head, text])
    out = []
    for head, text in merged:
        if len(text) <= MAX_SECTION:
            out.append((head, text))
            continue
        piece = ""
        for para in re.split(r"\n\s*\n", text):
            if piece and len(piece) + len(para) > MAX_SECTION:
                out.append((head, piece.strip()))
                piece = ""
            piece += para + "\n\n"
        if piece.strip():
            out.append((head, piece.strip()))
    return out


def section_text(s):
    return f"Page: {s['title']}\nSection: {s['heading']}\n\n{s['text']}"


def figure_text(f):
    return f"{f['name']}. {f['quote']}"


def embed(texts, key):
    """One packed, length-1 row per text."""
    rows = []
    for i in range(0, len(texts), 32):
        body = json.dumps({"model": MODEL, "input": [t[:6000] for t in texts[i:i + 32]]}).encode()
        for attempt in range(5):
            try:
                req = urllib.request.Request("https://api.mistral.ai/v1/embeddings", data=body,
                                             headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
                data = json.loads(urllib.request.urlopen(req, timeout=120).read())["data"]
                break
            except (urllib.error.URLError, TimeoutError) as e:
                status = getattr(e, "code", 0)
                if attempt == 4 or status in (400, 401, 403, 422):
                    sys.exit(f"Mistral refused or did not answer (HTTP {status}). Nothing was published.")
                time.sleep(3 * (attempt + 1))
        for d in sorted(data, key=lambda d: d["index"]):
            v = d["embedding"]
            if len(v) != DIMS:
                sys.exit(f"Mistral sent {len(v)} numbers per section, expected {DIMS}. Nothing was published.")
            norm = math.sqrt(sum(x * x for x in v)) or 1.0
            rows.append(struct.pack(f"<{DIMS}f", *[x / norm for x in v]))
    return rows


def known_rows(folder, items_file, emb_file, to_text):
    """{text: row} from the last build, {} if there is none or its files don't match each other."""
    try:
        items = json.loads((folder / items_file).read_text(encoding="utf-8"))
        items = items["figures"] if isinstance(items, dict) else items
        blob = (folder / emb_file).read_bytes()
    except (OSError, ValueError, KeyError):
        return {}
    if len(blob) != len(items) * ROW:
        return {}
    return {to_text(x): blob[i * ROW:(i + 1) * ROW] for i, x in enumerate(items)}


def fill_rows(texts, known, key, what):
    todo = [t for t in dict.fromkeys(texts) if t not in known]
    print(f"{what}: {len(texts)}, of which {len(todo)} new or changed", flush=True)
    if todo and not key:
        sys.exit("MISTRAL_API_KEY is missing. Nothing was published.")
    known = {**known, **dict(zip(todo, embed(todo, key)))}
    return b"".join(known[t] for t in texts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prev", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--allow-loss", action="store_true", help="publish even if many sections are gone")
    args = ap.parse_args()
    key = os.environ.get("MISTRAL_API_KEY", "").strip()

    try:
        old = json.loads((args.prev / "manifest.json").read_text())
    except (OSError, ValueError):
        old = {}
    prev = args.prev / str(old.get("version", "none"))

    pages = [e for e in build_snippets() if e["slug"] and not {"sources", "source"} & set(e["filename"].split("/")[:-1])]
    sections = []
    for e in pages:
        md = (ROOT / "wiki" / e["filename"]).read_text(encoding="utf-8")
        for head, text in split_sections(clean(md)):
            sections.append({"id": len(sections), "slug": e["slug"].lower(), "title": (e["label"] or e["slug"]).strip(),
                             "path": "wiki/" + e["filename"], "heading": head, "text": text})
    print(f"{len(pages)} pages, {len(sections)} sections", flush=True)
    if not sections:
        sys.exit("No sections found. Nothing was published.")
    if len(sections) < old.get("sections", 0) * (1 - MAX_LOSS) and not args.allow_loss:
        sys.exit(f"Only {len(sections)} sections, the last build had {old['sections']}. Nothing was published. "
                 "If that is right, start this job by hand with 'allow_loss' ticked.")

    postings, doclen = {}, []
    for s in sections:
        toks = tokens(s["title"]) * 2 + tokens(s["heading"]) * 2 + tokens(s["text"])
        doclen.append(len(toks))
        for t, c in Counter(toks).items():
            postings.setdefault(t, []).append([s["id"], c])

    figures_raw = (ROOT / "data" / "figures" / "official-figures.json").read_bytes()
    figures = json.loads(figures_raw)["figures"]

    # Same content as the last build: stop here, so apps have nothing to download.
    dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")).encode()  # noqa: E731
    files = {"sections.json": dump(sections),
             "bm25.json": dump({"avgdl": sum(doclen) / len(doclen), "doclen": doclen, "postings": postings}),
             "official-figures.json": figures_raw}
    digest = hashlib.sha256(MODEL.encode())
    for name in sorted(files):
        digest.update(files[name])
    content = digest.hexdigest()[:16]
    if content == old.get("content"):
        print("No change since the last build.")
        return

    files["emb-mistral-embed.f32"] = fill_rows([section_text(s) for s in sections],
                                               known_rows(prev, "sections.json", "emb-mistral-embed.f32", section_text), key, "sections")
    files["emb-official.f32"] = fill_rows([figure_text(f) for f in figures],
                                          known_rows(prev, "official-figures.json", "emb-official.f32", figure_text), key, "figures")
    # The version covers the fingerprints and the time too: GitHub remembers a file's address for 5 minutes,
    # so an address must never be reused for a file that differs, even slightly.
    built = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
    for part in (files["emb-mistral-embed.f32"], files["emb-official.f32"], built.encode()):
        digest.update(part)
    version = digest.hexdigest()[:16]
    files["meta.json"] = dump({"version": version, "built": built, "pages": len(pages), "sections": len(sections), "model": MODEL, "dims": DIMS})

    folder = args.out / version
    folder.mkdir(parents=True, exist_ok=True)
    for name, blob in files.items():
        (folder / name).write_bytes(blob)
    (args.out / "manifest.json").write_text(json.dumps({
        "version": version, "content": content, "built": built, "pages": len(pages), "sections": len(sections), "figures": len(figures),
        "model": MODEL, "dims": DIMS,
        "files": {n: {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()} for n, b in sorted(files.items())},
    }, indent=1) + "\n")
    print(f"Built version {version}, {sum(map(len, files.values())) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
