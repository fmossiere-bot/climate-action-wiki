#!/usr/bin/env python3
"""
build_reports.py
Builds the search files for the report library, so an app can find the right page of the right report.

    python3 .github/scripts/build_reports.py --prev _prev --out _out

Reads data/reports/<slug>/: report.json (the record) and passages.jsonl or notes.jsonl (see data/README.md).
Only the newest edition of a series is used. Each passage gets a "meaning fingerprint" (mistral-embed).

--prev is the last build (the reports-data branch): passages that have not changed keep their fingerprint.
Kept apart from the wiki's search files, so a small wiki edit never makes apps download the reports again.

Writes to --out:
  manifest.json                 version, content, counts, and size + SHA-256 of each file
  <version>/reports.json        {"reports": {slug: record}, "passages": [{report, page, heading, text}]}
  <version>/emb-reports.f32     float32, one row of 1,024 per passage, length 1

Needs MISTRAL_API_KEY.
"""
import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_search import DIMS, MODEL, ROOT, ROW, fill_rows  # noqa: E402

FOLDER = ROOT / "data" / "reports"
SHOWN = ("title", "publisher", "publisher_short", "year", "place", "page_url", "pdf_url", "reuse", "licence", "licence_url")
MAX_TEXT = 2500


def load():
    """The records to search and their passages. Stops at the first thing that is wrong."""
    records = {}
    for f in sorted(FOLDER.glob("*/report.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        missing = [k for k in SHOWN if k not in r]
        if r.get("slug") != f.parent.name or missing or r["reuse"] not in ("text", "notes") or not r["page_url"].startswith("https://"):
            sys.exit(f"{f.parent.name}: the record is not complete ({', '.join(missing) or 'slug, reuse or page_url'}). Nothing was published.")
        if r["reuse"] == "notes" and (f.parent / "passages.jsonl").exists():
            sys.exit(f"{f.parent.name}: marked 'notes', but it holds the report's own text. Nothing was published.")
        records[r["slug"]] = r
    newest = {}
    for r in records.values():
        if r.get("series"):
            newest[r["series"]] = max(newest.get(r["series"], 0), r["year"])
    records = {s: r for s, r in records.items() if not r.get("series") or r["year"] == newest[r["series"]]}
    passages = []
    for slug, r in records.items():
        name = "passages.jsonl" if r["reuse"] == "text" else "notes.jsonl"
        for line in (FOLDER / slug / name).read_text(encoding="utf-8").splitlines():
            if line.strip():
                p = json.loads(line)
                if not p["text"].strip() or len(p["text"]) > MAX_TEXT or not isinstance(p["page"], int):
                    sys.exit(f"{slug}: a passage is empty, too long or has no page. Nothing was published.")
                passages.append({"report": slug, "page": p["page"], "heading": p["heading"], "text": p["text"]})
    return {s: {k: r[k] for k in SHOWN} for s, r in records.items()}, passages


def passage_text(p, reports):
    r = reports[p["report"]]
    return (f"{r['title']} ({r['publisher']}, {r['year']})" + (f", {p['heading']}" if p["heading"] else "") + f":\n{p['text']}")


def known_rows(folder):
    """{text: row} from the last build, {} if there is none or its files don't match each other."""
    try:
        old = json.loads((folder / "reports.json").read_text(encoding="utf-8"))
        blob = (folder / "emb-reports.f32").read_bytes()
        if len(blob) != len(old["passages"]) * ROW:
            return {}
        return {passage_text(p, old["reports"]): blob[i * ROW:(i + 1) * ROW] for i, p in enumerate(old["passages"])}
    except (OSError, ValueError, KeyError):
        return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prev", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    try:
        old = json.loads((args.prev / "manifest.json").read_text())
    except (OSError, ValueError):
        old = {}

    reports, passages = load()
    print(f"{len(reports)} reports, {len(passages)} passages", flush=True)
    if not passages:
        sys.exit("No passages found. Nothing was published.")
    data = json.dumps({"reports": reports, "passages": passages}, ensure_ascii=False, separators=(",", ":")).encode()
    content = hashlib.sha256(MODEL.encode() + data).hexdigest()[:16]
    if content == old.get("content"):
        print("No change since the last build.")
        return

    rows = fill_rows([passage_text(p, reports) for p in passages], known_rows(args.prev / str(old.get("version", "none"))),
                     os.environ.get("MISTRAL_API_KEY", "").strip(), "passages")
    files = {"reports.json": data, "emb-reports.f32": rows}
    built = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())
    version = hashlib.sha256(data + rows + built.encode()).hexdigest()[:16]   # an address is never reused (GitHub caches 5 minutes)
    folder = args.out / version
    folder.mkdir(parents=True, exist_ok=True)
    for name, blob in files.items():
        (folder / name).write_bytes(blob)
    (args.out / "manifest.json").write_text(json.dumps({
        "version": version, "content": content, "built": built, "reports": len(reports), "passages": len(passages), "model": MODEL, "dims": DIMS,
        "files": {n: {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()} for n, b in sorted(files.items())},
    }, indent=1) + "\n")
    print(f"Built version {version}, {sum(map(len, files.values())) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
