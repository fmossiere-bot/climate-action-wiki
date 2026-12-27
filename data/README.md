# Shared data

Data that any app using this wiki can read. The wiki pages explain; these files give checked numbers.
Each app decides for itself what to use and how to show it.

| File | What it holds |
|---|---|
| `figures/official-figures.json` | 132 official figures for Ireland, each with its source, page, date and link |
| `figures/approved-sites.json` | The sites a figure may come from, by level of trust |
| `reports/<name>/` | 47 vetted reports: where each one comes from, and its passages or notes with page numbers |

## Search files

To find the right passage of the wiki, not just the right page, read the `search-data` branch. A GitHub job
(`build-search.yml`) rebuilds it a minute or two after any page or figure changes. Never edit or merge that branch.

1. Read `https://raw.githubusercontent.com/fmossiere-bot/climate-action-wiki/search-data/manifest.json`.
2. If its `version` is new to you, download the files from the folder with that name and check each one's `sha256`.
3. Compare a question (embedded with `mistral-embed`) with the rows of `emb-mistral-embed.f32`: row n is section n of
   `sections.json`. `emb-official.f32` does the same for the official figures. `bm25.json` is a keyword index, for when
   embeddings are not available.

## Reports

Each folder in `reports/` holds one report:

- `report.json`: title, publisher, year, series, the publisher's page (`page_url`), the PDF (`pdf_url`), licence and `reuse`.
- `passages.jsonl` when `reuse` is `text`: the publisher's own words. The licence allows republishing with credit.
- `notes.jsonl` when `reuse` is `notes`: short notes in our own words, because the licence does not allow republishing the text.

Each line has a `page`, which is the page of the PDF: `pdf_url#page=N` opens it. PDFs are never stored here.
When two reports share a `series`, only the newest is searched.

`build-reports.yml` turns them into search files on the `reports-data` branch, read the same way as the ones above:
row n of `emb-reports.f32` is passage n of `reports.json`.

## One figure

| Field | Meaning |
|---|---|
| `id` | Never changes, so apps can refer to it |
| `name`, `topic` | What is measured |
| `value`, `unit`, `period` | The figure, and the year or period it covers |
| `quote` | The sentence or table row it comes from, in the publisher's words |
| `source`, `url` | Publisher, title, page and date. The link opens the page itself where possible |
| `checked` | The day the figure was checked against its source |
| `derived` | `true` if it was calculated from the quoted numbers: say so when showing it |
| `close_measure` | `true` if it is close to what `name` says, but not exactly the same: read `note` first |
| `note` | What the figure includes, leaves out, or whether it is provisional |
| `refresh` | `yearly` for figures checked every year, `none` for one-off facts |
| `pin` | Optional search words: always offer this figure when a cost question contains them |

## Rules

1. Always show the source and the period with a figure.
2. If they disagree, trust the figures first, then the reports, then the wiki pages. Between a report and a page, the newer one wins.
3. Figures are refreshed once a year and reviewed by a person before they are changed here.
4. This repository is public: no private notes, no keys, no PDFs, and no report text unless its licence allows it.

The figures and report passages belong to their publishers, and are shown here with credit and a link.

The 2026/2027 plan came out on 16 December 2026 and is in `reports/climate-action-plan-2026-2027/`.
