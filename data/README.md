# Shared data

Data that any app using this wiki can read. The wiki pages explain; these files give checked numbers.
Each app decides for itself what to use and how to show it.

| File | What it holds |
|---|---|
| `figures/official-figures.json` | 132 official figures for Ireland, each with its source, page, date and link |
| `figures/approved-sites.json` | The sites a figure may come from, by level of trust |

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
2. If a figure and a wiki page disagree, the figure wins.
3. Figures are refreshed once a year and reviewed by a person before they are changed here.
4. This repository is public: no private notes, no keys, and no full text of reports.

The figures belong to their publishers. They are quoted here briefly, with credit and a link.

To recheck: figures i041, i197, i228, i385 and i431 come from the Climate Action Plan 2025 or its progress report.
The 2026/2027 plan came out on 16 December 2026.
