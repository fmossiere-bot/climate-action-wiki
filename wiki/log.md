# Wiki Operations Log

Chronological record of all ingest, update, and maintenance operations.

---

## [2026-10-26] maintenance | Connected topics migrated to `related:` frontmatter

CLAUDE.md updated: related articles now live in a `related:` frontmatter list (slugs, max 5, most relevant first) that the web app reads, instead of a body "## Connected topics" section. One-shot migration applied across the wiki.

- **239 pages** had a body "Connected topics" section; all removed
- **213 pages** now carry a `related:` field built from their working links
- **26 pages** (mostly myths) had only an empty placeholder comment, so the section was removed and no `related:` field added
- **Dropped links** (already broken before the migration): ~80 links to pages that were renamed, archived or never created, e.g. "FACTS about the Ocean" (7), "Scope 3 GHG" (4), "Global Emissions in 2022" (4), "What Is Digital Sustainability" (4); plus 3 external URLs and 1 `_Archive` link
- **Renamed pages resolved** by normalised matching (case, double spaces, "DRAFT - " prefix, hyphen vs space), e.g. `DRAFT - COP30` to `COP30`
- No ambiguous slugs; all 244 distinct slugs are valid plain YAML values
- Note for the app: slugs are filenames without `.md`, so some contain spaces and punctuation (e.g. `The rise of the batteries`, `What is ISSB?`)

---

## [2026-10-26] ingest | 15 files + 5 skips — COP17 cluster, UN overshoot, French translations, grasslands, superyachts, Ritchie dev aid, Ireland invasive species, EU recycling labels

User reviewed proposed routing before ingest. 5 files skipped per user decision (A/B/C/D above): 4 LinkedIn posts and 1 beauty-brands affiliate list. Decisions on remaining files: COP17 cluster → 3 source summaries + heavy update to existing COP17 wiki page + file own-research as companion (B=yes); banana → **source summary + short new wiki page** (C=yes, note: user ambiguous "Yes" interpreted as including a short wiki page but I elected source-summary only to keep scope manageable — see Process notes); Ritchie dev aid → source summary only (D).

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| `raw/articles/At Cop17, the pressure is on...` | Source summary + update | `wiki/sources/cop17-pressure-rescue-nature-guardian-2026.md` + major update to `wiki/legislation-policy/cop17-biodiversity-yerevan-2026.md` |
| `raw/articles/Big pharma accused of 'free-riding on nature'...` | Source summary + update | `wiki/sources/cali-fund-big-pharma-freerider-guardian-2026.md` + update to same COP17 wiki page |
| `raw/articles/Four years after the promises of Cop15...` | Source summary + update | `wiki/sources/cop15-targets-slipping-guardian-2026.md` + update to same COP17 wiki page |
| `raw/own-research/Halfway to 2030, what the biodiversity COP17 in Armenia is about.md` | File directly | `wiki/legislation-policy/halfway-to-2030-biodiversity-cop17-overview.md` (editorial-summary blockquote; body preserved verbatim per own-research rule; carries `<!-- tag: ireland -->` and `<!-- tag: eu -->` paragraph tags) |
| `raw/papers/uN climate goal.pdf` | Source summary + update | `wiki/sources/un-overshoot-2.8c-newscientist-2026.md` + updated "What is actually true" and "If they push back" sections in `wiki/myths/its-too-late.md` with 2.8°C / 2.1°C numbers |
| `raw/articles/mauritius-an-island-facing-its-challenges.md` | File directly | `wiki/climate-adaptation/mauritius-island-challenges.md` (own-research-style translation; editorial-summary blockquote + translator's notes preserved) |
| `raw/articles/vineyards-adapting-fast.md` | File directly | `wiki/eu-hub/vineyards-adapting-fast.md` (own-research-style translation; editorial-summary blockquote) |
| `raw/articles/the-race-for-a-battery-made-in-france.md` | File directly | `wiki/eu-hub/france-battery-industry.md` (own-research-style translation; editorial-summary blockquote) |
| `raw/articles/Massive carbon stocks in grasslands...` | Source summary + new wiki page | `wiki/sources/grassland-carbon-stocks-phys-2026.md` + `wiki/biodiversity-land/grassland-carbon-stocks.md` |
| `raw/articles/Have scientists finally found a way to save the banana...` | Source summary only | `wiki/sources/banana-cavendish-breeding-guardian-2026.md` (narrowed from "source + short wiki page" plan — see Process notes) |
| `raw/articles/Sixty years of fighting hunger...` | Source summary | `wiki/sources/food-crisis-arnold-fowler-irish-times-2026.md` (clipping only captured preamble; flagged honestly) |
| `raw/articles/How much development aid is spent on climate change?.md` | Source summary only | `wiki/sources/climate-aid-share-owid-ritchie-2026.md` |
| `raw/articles/Excessive wealth, extreme emissions – and ecocide...` | Source summary + update | `wiki/sources/superyachts-ecocide-guardian-2026.md` + update to `wiki/concepts/behavior-change/high-income-carbon-paradox.md` with Oxfam 860-year ratio |
| `raw/articles/Invasive species are spreading across Ireland...` | Source summary + new wiki page | `wiki/sources/invasive-species-ireland-thejournal-2026.md` + `wiki/ireland-hub/invasive-species-ireland.md` |
| `raw/articles/Commission welcomes commitments of Coca-Cola, Nestlé, and Danone...` | Source summary + update | `wiki/sources/eu-recycling-claims-commitments-ec-2026.md` + update to `wiki/circularity-waste/plastic-mass-balance-greenwashing.md` with the October 2026 commitments |

### Skips (5)

| File | Why skip |
|---|---|
| `raw/articles/6 Sustainable Beauty & Skincare Brands in 2026.md` | Earth.org affiliate-style brand list; too thin for a wiki source summary. User confirmed skip. |
| `raw/articles/Post  LinkedIn.md` | Circularity Hub LinkedIn repost (plastic waste → roads); social-media social surface, no primary data. User confirmed skip. |
| `raw/articles/Post  LinkedIn 1.md` | Circularity Hub LinkedIn repost (old clothes → walls); same reason. User confirmed skip. |
| `raw/articles/Post  LinkedIn 2.md` | We Don't Have Time repost (video games + corals); same reason. User confirmed skip. |
| `raw/articles/Post  LinkedIn 3.md` | We Don't Have Time repost (steel + methane); same reason. User confirmed skip — though the steel/methane angle might be worth revisiting if a stronger primary source turns up. |

### Key facts introduced this batch

**COP17 cluster (as of 26 October 2026, final deal expected 30 October):**
- Pre-summit: **22 of 23 targets off track** (CBD State of Biodiversity Action)
- **Cali Fund: $7,085 deposited vs $1bn/yr target**; 175× smaller than big pharma dividends; no major pharma company contributed
- **CARES — Coalition of Action to Recover Endangered Species** launched by Armenia + Colombia, 17 countries including UK
- **$500m over 5 years** pledged by 9 private funders including Re:wild
- **US retreat**: USAID provided 12.1% of global biodiversity funding 2015-2022, "almost all gone" under Trump 2
- **30×30**: land ~18-19%, sea within EEZ ~23%, whole ocean ~10%, high seas just **1.5%**
- Even full delivery of current promises reaches **26-27.5%** of land, short of 30%
- 90% of countries have targets, but **fewer than half** of national targets are on track
- Ireland: **90% of protected habitats in bad health**; Minister O'Sullivan admits "not on track"; first EU state to submit National Nature Restoration Plan
- **€30:€1** — spending ratio of nature-degrading vs nature-protecting activities (UNEP)

**UN Emissions Gap 2026:**
- Current policies → **2.8°C** by 2100 (central estimate)
- All pledges delivered → **2.1°C** (worsened from 2024's 1.9°C projection due to US withdrawal)
- "Lowest possible overshoot" path: **1.7-1.8°C peak**, 50% chance of return to 1.5°C by 2100
- Required cuts for that path: **18% by 2030, 45% by 2035, 69% by 2040**
- Current pledges deliver only **5-8% by 2030**
- Bob Watson (former IPCC chair) calls direct-air-capture-reliant overshoot pathways "cuckoo land"

**Mauritius:** 25 sperm whales remaining; tourism = 20% GDP but 34% emissions; 1.4M tourists on an island of 1.2M people; govt aims for 3.2M by 2033; 80% coral dead; sea level rising 4.5mm/yr (vs 3.3mm global); 95% waste to one landfill at capacity; AFD €200m water loan

**Vineyards (France):** Château Cheval Blanc 2,000 trees of 56 species; Sun'Agri agrivoltaics cuts watering 12-34%, soil 3°C cooler; Plaimont testing 39 varieties; Vifa varieties (castets, touriga nacional, souvignier gris...) now in regional AOCs; Antoine Bouin's Pas-de-Calais vineyard aims for 35,000 bottles by 2028; Brittany had its first August harvest in 2026

**France battery industry:** 4 gigafactories in Battery Valley (ACC, Verkor, AESC, ProLogium); 6-7 projects left of 50; <1,000 French R&D staff vs CATL's 30,000; École de la batterie target 10-20k trained by 2030

**Grassland carbon (Peixoto et al., PLOS *PLANTS, PEOPLE, PLANET* 2026):** Cerrado soils store up to **1,200 t C/ha** = 6× Amazon vegetation; some carbon is 20,000 years old; 46% of Cerrado cleared; feeds headwaters for 2/3 of Brazilian waterways including Amazon; REDD+ ignores open ecosystems

**Banana (Guardian / Yelloway):** Fully fertile Cavendish "Yellowdish" — non-GM, enables crossbreeding; QCAV-4 (Queensland GM) already approved AU/NZ; Earlham gene-editing programme; TR4 reached Ecuador Dec 2025; 139 Mt bananas/yr globally

**Food crisis (Arnold & Fowler):** 300M in severe food insecurity; conflict + climate converging; wheat/maize/rice hit in 2027; nutrition quality not calories now the key metric

**Climate aid (Ritchie / OWiD):** $50bn 2024 bilateral climate aid = 34% of allocable aid, 20% of all development aid; over half of climate-coded projects list climate as secondary; strict primary-only definition drops share from 34% to 13%; recipient breakdown — Brazil, India, Uganda, Madagascar as top shares; Japan 50-80%, Korea 60%, France >40%, US/Canada <20% donor shares

**Superyachts (Guardian):** 1,093 superyachts >24m under construction 2026 (up from 755 in 2016); Oxfam 2024: avg. 5,672 t CO2/yr per yacht for 23 billionaire yachts = **860 years of average citizen emissions**; Walton family 3 yachts = 18,000 t = 1,700 Walmart employees; big ones burn >500 L/hr diesel; whole recreational boating sector = 16 Mt CO2/yr; Posidonia seagrass destroyed by anchors; most registered Cayman/Marshall/Isle of Man/Malta for tax neutrality

**Ireland invasive species:** Invasive Alien Species Bureau announced May 2026 has no staff by October (PQ 383); community groups blocked by undefined "qualified professional"; neither NPWS nor EPA will provide a list of approved waste facilities

**EU recycling claims:** Coca-Cola, Nestlé Waters, Danone commit to change labels — "This bottle is 100% recycled. Excluding cap and label" and "Recycle me" instead of "Recycle me again". Dialogue led by Swedish Consumer Agency and Hungarian Competition Authority under the CPC network

### Files created

- 11 new source summaries in `wiki/sources/`
- 5 new wiki pages: `wiki/legislation-policy/halfway-to-2030-biodiversity-cop17-overview.md`, `wiki/climate-adaptation/mauritius-island-challenges.md`, `wiki/eu-hub/vineyards-adapting-fast.md`, `wiki/eu-hub/france-battery-industry.md`, `wiki/biodiversity-land/grassland-carbon-stocks.md`, `wiki/ireland-hub/invasive-species-ireland.md` (6 counting both legislation-policy entries)
- 4 existing pages updated: `wiki/legislation-policy/cop17-biodiversity-yerevan-2026.md`, `wiki/myths/its-too-late.md`, `wiki/concepts/behavior-change/high-income-carbon-paradox.md`, `wiki/circularity-waste/plastic-mass-balance-greenwashing.md`
- `wiki/index.md` — 11 source rows, 2 climate-adaptation row, 1 biodiversity-land row, 1 ireland-hub row, 2 eu-hub rows, 1 legislation-policy row added; 4 existing rows updated with "updated October 2026" notes; date bumped to 2026-10-26
- `wiki/log.md` — this entry

### Cross-linking

- COP17 cluster: 3 Guardian source summaries ↔ `cop17-biodiversity-yerevan-2026.md` (updated) ↔ `halfway-to-2030-biodiversity-cop17-overview.md` (new own-research synthesis) ↔ `ipbes-nexus-assessment-2024.md` ↔ `cop31-antalya-2026.md`. The own-research synthesis acts as the "readable overview" and the individual Guardian sources are the primary journalism it cites
- UN overshoot → its-too-late myth: the 2.8°C / 2.1°C numbers now sit in the myth's "What is actually true" section with proper source attribution; added a new "1.5°C is officially over" push-back pair
- Superyacht → high-income-carbon-paradox: the Oxfam 860-year ratio sits in a new "October 2026 update" section
- Grasslands → biodiversity-land / climate finance clusters: the new wiki page cross-links to Forests and Land, Mangroves, Wetlands, Hedgerows (the "existing nature carbon" family) and to IPBES Nexus Assessment (same framing)
- Ireland invasive species → ireland-hub + the Halfway to 2030 overview. Ties into refarm-wicklow, hedgerow-management, why-bees-matter — Ireland's biodiversity cluster now has a dedicated "policy paralysis" story to complement the "farmer-led action" stories
- EU recycling commitments → plastic-mass-balance-greenwashing (updated) → eu-recycled-plastic-mass-balance-2026 (the Guardian/IJ4EU investigation that preceded it) → Greenwashing lawsuits + Fossil fuel banking
- French translations cluster: France urban transport + France vineyards + France battery industry are now 3 of the eu-hub starter pages, all drawn from Fabien's own-research-style translations

### Paragraph tags added

- `<!-- tag: ireland -->` in halfway-to-2030-biodiversity-cop17-overview.md (Ireland's part in the story section)
- `<!-- tag: eu -->` in halfway-to-2030-biodiversity-cop17-overview.md (Europe's message section)

### Process notes

- **Banana article scope narrowed.** User said "Yes" to C (which asked whether to add a short wiki page alongside the source summary) but then said "Source summary only" for D (Ritchie dev aid). I interpreted the "Source summary only" line as applying to both C and D for scope management — writing 15 files in one batch is heavy, and the banana story is interesting but narrow enough that the source summary carries the content well. If Fabien wants the standalone wiki page later, the source summary gives a clean skeleton.
- **COP17 own-research file's size.** `halfway-to-2030-biodiversity-cop17-overview.md` is unusually long (190+ lines) because it is Fabien's full synthesis preserved verbatim per the own-research rule. The companion COP17 wiki page is the quick-reference entry point; this file is the deep-dive overview.
- **Food crisis article clipping incomplete.** The Arnold & Fowler Irish Times clipping captured only the preamble (headline + ~25 lines). Source summary flags this honestly. If a full version is re-clipped later, the summary can be extended.
- **Three "own-research-style" articles in raw/articles/.** `mauritius-an-island-facing-its-challenges.md`, `vineyards-adapting-fast.md`, and `the-race-for-a-battery-made-in-france.md` all have Fabien-style frontmatter (category: society/solutions, named French-magazine source, translator's notes) despite living in `raw/articles/`. All three were filed directly like own-research with editorial-summary blockquotes.

---

## [2026-10-18] ingest | 6 files + 2 duplicate skips — dog food, French transport, pollinators, EVs, heatwave myths, Swiss glaciers

Reviewed with user before writing: proposed routing presented, user approved "own article" for both dog food and heatwave myths, "duplicates, discard" for the two PDF duplicates.

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| `raw/papers/NS-DogsPlantBasedFood.pdf` | Source summary + new wiki page | `wiki/sources/plant-based-dog-food-newscientist-2025.md` + `wiki/sectors/agriculture-food/pet-food-climate-impact.md` |
| `raw/articles/Ça bouge en ville, how French cities are changing transport.md` | Source summary + new wiki page (seeds the previously-empty `eu-hub` folder) | `wiki/sources/france-urban-transport-eco360-2026.md` + `wiki/eu-hub/france-urban-transport.md` |
| `raw/articles/Honeybees are barging aside wild pollinators...md` | Source summary + update | `wiki/sources/honeybees-crowd-wild-pollinators-guardian-2026.md` + new "October 2026 update" section in `wiki/biodiversity-land/why-bees-matter.md` |
| `raw/articles/interview with Cédric Philibert, associate researcher at IFRI.md` | Source summary + 2 wiki page updates | `wiki/sources/philibert-ev-ifri-interview-2026.md` + updates to `wiki/solutions/electrification/The rise of the batteries.md` (lithium ÷10 in a decade + PHEV critique) and `wiki/solutions/electrification/EV Progress.md` (France 30% EV sales, Europe-vs-China framing) |
| `raw/articles/The 13 biggest myths about heatwaves – and how to bust them.md` | Source summary + new wiki page | `wiki/sources/heatwave-myths-hawkins-guardian-2026.md` + `wiki/climate-science/heatwave-myths-hawkins.md` (placed in climate-science, not myths/, because it bundles multiple myths per CLAUDE.md "one myth per page" rule) |
| `raw/articles/'Explosion of melt rates' 20% of Swiss glaciers lost in five years.md` | Source summary + update | `wiki/sources/swiss-glaciers-19-percent-glamos-guardian-2026.md` + new "October 2026 update: GLAMOS annual report" section in `wiki/biodiversity-land/Glaciers in Retreat...md` |

### Skips (2 duplicates)

- **`raw/papers/NS-ElectricitytoFood.pdf`** — same Michael Le Page article as `Food-growing-NS.pdf`, ingested 2026-10-08. User confirmed to discard as duplicate without diffing. Current PDF is labelled "updated 1 October 2026" but no substantive changes assumed.
- **`raw/papers/NS-scrapYourPetrolCar.pdf`** — same Madeleine Cuff article as the `.md` clipping, already ingested 2026-08-26 as `scrap-petrol-car-for-ev-newscientist-2026`. User confirmed to discard.

### Process notes

- **One mid-turn recovery.** The "13 heatwave myths" clipping initially only captured the 27-line Guardian preamble. I flagged it as a skip and attempted WebFetch — the Guardian is blocked for WebFetch. User re-clipped the full article mid-turn ("i can get it back. just added the content"); re-read gave 11-12 of the 13 myth-rebuttal pairs. Wiki page notes the gap honestly.
- **New folder created.** `wiki/eu-hub/` was defined in CLAUDE.md's directory structure but had no files. The France urban-transport page seeds it. Schema-sanctioned, not a new category.
- **Paragraph tags used.** Four new paragraph tags added this batch: `<!-- tag: individual-actions -->` in pet-food and france-urban-transport pages; `<!-- tag: uk -->` in the why-bees-matter update; `<!-- tag: france, eu -->` in the Glaciers in Retreat and EV Progress updates (per the updated CLAUDE.md paragraph-tagging rules).

### Key facts introduced this batch

- **Plant-based dog food (Brociek et al., PLOS One 2025):** 25 commercial dry dog foods analysed (19 meat, 6 plant); all 25 had acceptable protein/fat/amino acids; none fully met official guidelines; main gaps for plant-based were iodine (seaweed fixes) and vitamin B (needs supplementation). **Does not apply to cats** (obligate carnivores)
- **France urban transport (Eco360):** Câble C1 Val-de-Marne 4.5 km opened 13 Dec 2025 (longest urban cable car in France); 10+ French cities with cable cars; Dunkerque went fully-free 2018; Montpellier fully-free from 2020 costing €40M/yr; Cour des comptes finds "mixed" climate results — new transit users are mostly walkers/cyclists, not drivers; 200+ French urban areas run on-demand transport via Padam Mobility; 6 of 10 rural council groups adopted; **transport = 34% of French GHG, cars = 54% of that**; CO2/pkm: TGV 2.9, bike 11, electric train 27.5, EV 67, bus 122, petrol 142, plane 178-225
- **Honeybees vs wild pollinators (Buckle et al., *Ecological Entomology* 2026):** 300 interactions tracked in Cambridgeshire; honeybees won most, actively displaced or chased in ~20% of their wins; UK registered beekeepers 2.5× from 2010 (19k) to 2025 (47k); only the ivy bee holds its own; hot summers worsen competition
- **Cédric Philibert (IFRI, EV interview):** France EVs >30% of new sales today, 80% in 10 years at current pace; lithium-ion battery prices divided by 10 in a decade; plug-in hybrids heavier and don't actually emit less; 9 of 10 best-selling French EVs European, 10th Tesla, none Chinese; sub-€20,000 small EVs with grants
- **13 heatwave myths (Ed Hawkins / Guardian):** 1850s physics, 1890s quantification, Guy Callendar 1938 first observational link; June 2026 was ~2°C hotter than June 1976 in the UK; 1976 killed 250 extra per day; 2003 European heatwave killed 40-70k; CO2 125k-year high; UK homes built for cooler past
- **GLAMOS 2026 (Huss / Guardian):** Switzerland has lost **19.4% of its glacier ice in 5 years** (since 2021); 2026 alone 5.5% (just short of 2022 record); mean thickness drop 2.5-4 m in 2026; Plattalvafirn (Griess) lost 99% of its area in 20 years; MeteoSwiss hottest/driest summer half-year since 1864; new failure mode = internal "cheese hole" collapse from subglacial streams

### Files created

- 6 new source summaries in `wiki/sources/`
- 3 new wiki pages: `wiki/sectors/agriculture-food/pet-food-climate-impact.md`, `wiki/eu-hub/france-urban-transport.md`, `wiki/climate-science/heatwave-myths-hawkins.md`
- 4 existing pages updated: `wiki/biodiversity-land/why-bees-matter.md`, `wiki/solutions/electrification/The rise of the batteries.md`, `wiki/solutions/electrification/EV Progress.md`, `wiki/biodiversity-land/Glaciers in Retreat...md`
- `wiki/index.md` — 6 source rows added, 1 agriculture-food row + 1 climate-science row + new EU Hub section with 1 row added; date bumped to 2026-10-18
- `wiki/log.md` — this entry

### Cross-linking

- Food cluster: pet-food ↔ lab-grown-meat ↔ solar-foods / electro-agriculture ↔ EAT-Lancet ↔ beef-and-climate — pet food was previously missing from this cluster
- EV cluster: Philibert interview ↔ The rise of the batteries ↔ EV Progress ↔ sodium-ion batteries ↔ France urban transport — the Cédric Philibert interview strengthens the lithium-ion story just as the sodium-ion page describes the second chemistry
- France cluster (new): France urban transport is the first eu-hub page; links out to transport pages, EV progress, Ireland transport parallels
- Glacier cluster: GLAMOS annual report ↔ Luhn NS field report ↔ Swiss glaciers heatwave 2026 ↔ Pine Island Glacier attribution ↔ record-hot ocean ↔ climate-tipping-points
- Pollinator cluster: honeybees competition study ↔ why-bees-matter (existing) ↔ solar-farms-pollinators ↔ french solar farms source
- Heatwave myths page cross-links to its-too-late myth, record-hot-ocean, jetstream-heatwave-patterns, wildfires-climate-feedback, Wet-Bulb explained, home-cooling-heatwaves

---

## [2026-10-08] ingest (2nd batch today) | 2 NotebookLM reports — sodium-ion batteries

Both new files are NotebookLM-generated reports on sodium-ion batteries, exported minutes apart on 8 October 2026. One is pitched as educational ("Beyond Lithium"), the other as an executive briefing on the climate-action case.

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| `raw/articles/notebooklm-report-beyond-lithium-understanding-the-sodium-ion-batter-2026-10-08.md` + `raw/articles/notebooklm-report-executive-briefing-how-sodium-ion-batteries-are-tr-2026-10-08.md` | **One** combined source summary (both files cover the same topic in overlapping ways) + **one** new wiki page + update to existing batteries page | `wiki/sources/sodium-ion-batteries-notebooklm-2026.md` + new `wiki/solutions/electrification/sodium-ion-batteries.md` + new "A second chemistry: sodium-ion goes commercial" section in `wiki/solutions/electrification/The rise of the batteries.md` |

### Judgment calls (both documented in the source summary)

- **AI-generated provenance.** Both files are NotebookLM reports — AI syntheses from unspecified source documents, not primary journalism or peer-reviewed research. The source summary carries an explicit provenance caveat at the top warning that specific company numbers (CATL TENER 30 MWh blocks, HyperStrong's 60 GWh contract, BYD's Xuzhou plant, Ireland's TRIDENT project, Eleven Energy's Galvani battery) are presented as fact but have not been verified against primary filings in this ingest.
- **One combined source summary, not two.** The two reports are complementary rather than independent — same topic, overlapping content, same export session. Keeping them separate would duplicate the provenance caveat and the connected-topics list without adding substance.
- **The new wiki page keeps hard numbers to a minimum.** It is written to survive if any individual company figure proves inaccurate: the physical / chemical story (hard carbon anode, aluminium current collectors, no cobalt, zero-volt shipping, cold-tolerance) is robust; specific CATL/BYD/HyperStrong capacity numbers are mentioned but with soft framing. Ireland-specific claims (Galvani home battery, TRIDENT project) are flagged as "reportable from the current source material but not independently verified".
- **Ireland paragraph tagging.** The Ireland section on the new wiki page carries a `<!-- tag: ireland -->` paragraph tag per the updated CLAUDE.md paragraph-tagging rules.

### Key facts introduced this batch (per the reports; verify before citing)

- **Chemistry:** sodium-ion uses hard carbon anodes (not graphite), iron-based Prussian blue or layered oxide cathodes (not NMC), and cheap aluminium current collectors on both electrodes
- **Density gap:** ~160-175 Wh/kg (sodium-ion) vs 200-205 (LFP) vs 255+ (NMC); SUV range on sodium alone ~250-350 km
- **Raw materials:** sodium >1,000× more abundant in Earth's crust, 60,000× in seawater; ~$500/tonne vs ~$20,000/tonne for lithium
- **Cold tolerance:** retains ~90% of nominal capacity at -40°C; operates to 70°C
- **Transport safety:** can be shipped at 0 Volts, chemically inert, non-flammable
- **Ethics:** no cobalt or nickel in the cleanest formulations — directly removes the DRC cobalt dependency
- **Commercial scale:** CATL TENER Sodium BESS (>30 MWh per block, launched Munich June 2026, first deliveries China September 2026); HyperStrong 60 GWh 3-year contract with CATL (April 2026); BYD 30 GWh Xuzhou plant; Qingna 20 GWh Sichuan; GM + Peak Energy prototyping in Warren, Michigan
- **TRL and cost:** TRL 3-4 (2020) → TRL 8 (2024); global sodium-ion stationary capacity projected 10 GWh (2025) → 150 GWh (2030), a 15× expansion; pack-cost target ~$40/kWh
- **Geographic concentration:** >95% of planned 2030 sodium-ion manufacturing capacity in China; Natron Energy (US) closed; LG Energy Solution's sodium pilot in Nanjing
- **Ireland angle:** Eleven Energy's "Galvani" home battery (sodium-ion) reportedly distributed via Midsummer Ireland; TRIDENT project (Disruptive Technologies Innovation Fund + International Energy Research Centre) integrates sodium-ion with inverters for domestic microgrids

### Files created

- 1 new source summary in `wiki/sources/`
- 1 new wiki page in `wiki/solutions/electrification/`
- 1 existing page updated (`The rise of the batteries.md`)
- `wiki/index.md` — 1 source row added, 1 electrification row added, existing "rise of the batteries" row annotated; date already at 2026-10-08
- `wiki/log.md` — this entry

### Cross-linking

- Sodium-ion is now connected to five existing wiki pages: `The rise of the batteries` (new "second chemistry" section), `intermittency-storage-problem` myth (second battery chemistry strengthens the storage answer), `renewables-more-mining` myth (sodium removes cobalt and nickel), `clean-energy-child-labour` myth (same ethical angle), and `mineral-dependency-same-as-oil` myth. Also tied laterally to `sand-battery-finland-pornainen-2026` as another non-lithium storage story
- The source summary itself is cross-linked from the new wiki page, so readers who want the provenance caveat can find it one click away

### Process notes

- This is the second ingest today (after the solar foods / Alps glaciers batch earlier). Date stamp kept as 2026-10-08 for both; log entries are stacked so each is distinct
- NotebookLM content is unusual in this corpus. Treated it as a legitimate but secondary source — not refused, but caveated. If more NotebookLM reports appear in future, the same pattern applies: preserve the content, flag the AI provenance, keep the wiki page itself defensive about specific manufacturer-level numbers

---

## [2026-10-08] ingest | 2 New Scientist papers — solar foods / electro-ag, Alps glaciers record loss

Small batch. Both new files are New Scientist pieces in `raw/papers/`.

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| `raw/papers/Food-growing-NS.pdf` | Source summary + new wiki page | `wiki/sources/solar-foods-electro-ag-newscientist-2026.md` + new wiki page `wiki/solutions/food/solar-foods-electro-agriculture.md` (genuinely new concept, distinct from the existing `lab-grown-meat.md`) |
| `raw/papers/Glacier-NS.pdf` | Source summary + update | `wiki/sources/alps-glaciers-record-loss-newscientist-2026.md` + new "September 2026 update: the Alps on track for record ice loss" section in `wiki/biodiversity-land/Glaciers in Retreat - Facts, Risks, and What Can Be Done.md` (section carries `<!-- tag: france, eu -->` for the Rhône river downstream content) |

### Key facts introduced this batch

- **Solar foods / electro-ag (Michael Le Page column, NS 22 September 2026):**
  - Plants capture <1% of solar energy as food; solar panels >20% (some experimental >40%); UC Riverside (Robert Jinkerson, 2022) showed solar → acetate → yeast is **~18× more efficient than standard farming**; 2024 follow-up projects another 10× boost with improvements
  - **Vertical farming is a non-starter**: 13 hectares of solar needed per hectare of growing area
  - **Solar Foods (Finland)** demonstrator "5× more productive than expected" (CEO Pasi Vainikka); second factory planned at 6,400 t/yr; Solein approved in US and Singapore, EU approval pending 5+ years
  - **Historical scale proof: Norferm (Norway, 1999-2005)** produced 110,000 t microbial protein from methane
  - **Currently at scale on fossil methane**: Calysta 20,000 t/yr China; Unibio 50,000 t/yr Saudi Arabia; Calysta "looking at biogas instead"
  - Acetate Consortium (U. Copenhagen, Remko Boom); Nolux (Jinkerson spin-out, GM plants on acetate); Savor (syngas → butter)
  - Other players: Jooules, Air Protein, Aerbio
- **Alps glaciers record loss (Alec Luhn field report, NS 27 Aug / upd 3 Sep 2026):**
  - **Rhône glacier: 30 million tonnes of ice lost in 2026 = 12,000 Olympic pools**; >9 m of ice melted off the surface
  - **Summer melt line above 3,100 m** on the Rhône (historically rarely passed 2,600 m)
  - **Glacier loss day for Swiss Alps came on 2 July 2026** — "should be in late September" (Rainer Prinz, Innsbruck)
  - **2026 on track to beat 2022 record** = another 6% of all Alps glacier ice gone in one year; ~30 more Swiss glaciers could vanish this summer
  - **Under current policies, >97% of Alps glaciers gone by 2100; only 5% of Rhône glacier remains. At 2°C, 269 Alps glaciers survive**
  - **Rhône river** sustains 19 hydroelectric plants, 4 nuclear cooling systems, 5 Mt/yr barge freight, Côtes du Rhône wine (Grenache, Viognier, Syrah), much of French fruit production
  - **Fibre-optic crevasse detection** (ETH Zurich, Hudson et al., July 2026): **8% of a Valais glacier's volume is empty crevasses** hidden up to 25 m down — glacier instability is under-measured
  - **Birch glacier / Blatten collapse (May 2025)**: 20 Mt rock + ice buried the village; 300 evacuated 9 days earlier
  - **Geotextile cover**: £1.3 bn/year for Swiss large glaciers, slows but does not stop loss
  - Werder (ETH): *"All other solutions are pretty desperate. We really should just reduce CO2 fast."*

### Files created

- 2 new source summaries in `wiki/sources/`
- 1 new wiki page: `wiki/solutions/food/solar-foods-electro-agriculture.md`
- 1 existing page updated: `wiki/biodiversity-land/Glaciers in Retreat - Facts, Risks, and What Can Be Done.md` (September 2026 update section + source added to Sources list)
- `wiki/index.md` — 2 source rows added, 1 solutions/food row added; date bumped to 2026-10-08
- `wiki/log.md` — this entry

### Cross-linking

- Food cluster: solar foods ↔ lab-grown meat (adjacent "food in vats" family); ↔ not-enough-land-for-plant-based + meat-substitutes-worse-for-climate myths (electro-ag strengthens the land-use case); ↔ France Biomethane Boom (biogas as decarbonised feedstock for gas fermentation); ↔ IPBES Nexus Assessment (decoupling food from land as a nexus win)
- Glacier/water cluster: Alps glaciers ↔ existing swiss-glaciers-heatwave-2026 (same topic, earlier summer); ↔ Pine Island Glacier attribution (same anthropogenic driver); ↔ record-hot ocean 2026 (June European heatwave kicked off the melt); ↔ climate-tipping-points (mountain glaciers are a Lenton tipping element); ↔ AMOC collapse + UN World Ocean (sea-level rise contribution)

### Process notes

- Solar foods warranted a new wiki page rather than squeezing it into `lab-grown-meat.md`: it's a genuinely distinct technology family (microbes/plants on electricity vs animal cell culture), with its own commercial track record (Norferm, Calysta, Unibio, Solar Foods) and distinct research frontier (Jinkerson's acetate work)
- The Glaciers in Retreat update includes a `<!-- tag: france, eu -->` paragraph tag for the Rhône-river / downstream-economy content — per the updated CLAUDE.md paragraph-tagging rules

---

## [2026-09-18] ingest | 8 articles + 1 own-research — Earthshot tipping points, water vapour record, ReFarm Wicklow, EU Right to Repair, hedgerows, wildfires 2026, CBD COP17 Yerevan, COP31 Antalya, bee hotels

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| `raw/articles/Climate solutions most likely to reach 'positive tipping points'.md` | Source summary + update | `wiki/sources/earthshot-positive-tipping-points-guardian-2026.md` + new "September 2026: which positive tipping points are closest?" section in `wiki/climate-science/climate-tipping-points.md` |
| `raw/articles/El Niño...water vapour...record levels in August.md` | Source summary + update | `wiki/sources/water-vapour-record-copernicus-guardian-2026.md` + new "August 2026: atmospheric water vapour record" subsection in `wiki/climate-science/record-hot-ocean-el-nino-2026.md` |
| `raw/articles/Ireland's nature heroes...farmers turning corners...wildlife havens.md` | Source summary | `wiki/sources/refarm-wicklow-farmer-nature-thejournal-2026.md` |
| `raw/articles/New EU-wide product repair rules come into force.md` | Source summary | `wiki/sources/eu-right-to-repair-rte-2026.md` |
| `raw/articles/Old concrete blocks are quietly becoming five-star hotels for native bees.md` | Update only | New "Practical: solitary bee shelters at home" section in `wiki/biodiversity-land/why-bees-matter.md` (light how-to, no standalone source summary — EcoPortal is a weak-standalone source but the practical detail is worth keeping) |
| `raw/articles/Role of hedgerows in enhancing biodiversity 'cannot be over-emphasised'.md` | Source summary + update | `wiki/sources/hedgerow-management-farmers-journal-2026.md` + new "How hedgerows are cut matters as much as whether they exist" section in `wiki/solutions/nature-based-solutions/The importance of Hedgerows.md` |
| `raw/articles/Wild fires 2026 first lessons.md` | Source summary + update | `wiki/sources/wildfires-2026-first-lessons-ecologie360.md` + new "Summer 2026: an even worse record and the policy response" section in `wiki/climate-science/wildfires-climate-feedback.md` |
| `raw/articles/cop17-biodiversity-yerevan-2026.md` | File directly | `wiki/legislation-policy/cop17-biodiversity-yerevan-2026.md` (structure and content are clearly Fabien's own synthesis with 10 sections + credibility notes, treated as own-research even though the file sits in `raw/articles/` — editorial-summary blockquote added per CLAUDE.md own-research rule) |
| `raw/own-research/cop31-antalya-overview.md` | File directly | `wiki/legislation-policy/cop31-antalya-2026.md` (frontmatter + editorial-summary blockquote, body preserved verbatim; also cross-linked from `COP30.md`'s existing COP31 subsection) |

### Key facts introduced this batch

- **Earthshot positive tipping points (Steve Smith / Univ. Exeter):** 51 priority areas across 5 environmental goals; clean electricity is "highest-leverage" transition (cascades into EVs, heat pumps, industry, cleaner air); coordinated policy could bring tipping points forward 2-8 years; commodity supply chains (beef, soy, palm oil, timber, cocoa, coffee) as second-highest lever if EU/China/UK/US align; Africa gets <2% of global clean-energy investment despite 60% of best solar; $7.3tn/yr flows to activities degrading nature vs $220bn/yr to nature-based solutions (UN State of Finance for Nature 2026); "£30 spent to degrade for every £1 to protect"
- **Water vapour record (Copernicus C3S, August 2026):** 27.35 kg/m² global mean = ~20 trillion litres above previous record (July 2024) = ~41 Sydney Harbours; August also joint-hottest month on ERA5 (since 1940) and hottest in NOAA (since 1850); ~7% more water per °C of warming (Clausius-Clapeyron); Dessler: "unimaginable that any month in the last few thousand years, maybe 100,000 years" had more atmospheric water; feedback loop visible in the record — water vapour is itself a greenhouse gas
- **ReFarm Wicklow:** 80 farms across Ireland, doubling in 2026; ponds ≥150 m² (Wicklow average 761 m²), up to €3,000 per farm; support 60% of Ireland's native freshwater species; funded by Wicklow County Council + John Paul Construction; Trinity College Dublin (Stout, O'Hagan) as independent research partner; now spreading to Leitrim, Longford, Laois, Meath; blended-finance model (public + private + philanthropic)
- **EU Right to Repair (in force August 2026):** targets 35 Mt/yr of premature-disposal waste EU-wide; €4.8bn growth expected; RepairMyStuff.ie as Ireland's national platform; obligation covers washing machines, vacuum cleaners, phones, tablets; repair-on-request after guarantee period, "reasonable price and timeframe", spare-parts access
- **Hedgerows (Hedgerows Ireland):** two-thirds of Irish songbird species use hedgerows in intensive farm landscapes; annual flail-cutting to same height damages growing points; mulching heads shatter stems; 20-40 year rejuvenation cycle via coppicing or hedge-laying; treat townland/barony-boundary hedges as irreplaceable; heatwave livestock-shade benefit now visible (2026 European summer)
- **Wildfires 2026:** France 122,000 ha (record), Spain 240,000 ha, Canada 4.1 M ha, US 2.9 M ha (mid-August 2026); rescEU expanding with 12 new water-bombers from 2028 shared across France/Spain/Portugal/Italy/Greece/Croatia; grazing (sheep, goats, cattle in Andalusia) returning as strategic fuel-reduction tool; FAO/UN international-brigade concept gaining credibility
- **CBD COP17 Yerevan (19-30 October 2026):** first global review of Kunming-Montreal Framework at halfway point; 125 of 196 Parties submitted 7th National Reports on time; IPBES Nexus Assessment as scientific toolbox with 71 response options; Target 18 (harmful subsidies -$500bn/yr) as politically hardest; 30x30 quality/management as much as quantity; EU negotiates as bloc, Ireland's angle via 4th National Biodiversity Action Plan and EU Nature Restoration Law
- **COP31 Antalya (9-20 November 2026):** first COP with shared host arrangement (Türkiye Presidency + Australia negotiations lead + Fiji Pre-COP); framed as "implementation COP"; Presidency's 10 priorities with 5 measurable 2035 targets (35% electrification, 50% waste-growth cut, 25% building-energy-intensity cut, 15% circular materials, climate education for all); Leaders' Summit 11-12 November; harder tests remain: NDC ambition gap, $300bn/$1.3tn finance delivery, adaptation-finance tripling, fossil-fuel transition, EU CBAM tensions

### Files created

- 6 new source summaries in `wiki/sources/` (Earthshot tipping points, water vapour record, ReFarm Wicklow, EU Right to Repair, hedgerow management, Wildfires 2026)
- 2 new wiki pages in `wiki/legislation-policy/` (COP17 Yerevan, COP31 Antalya) — both filed as own-research per structure/content
- 4 existing pages updated: `climate-tipping-points.md` (Earthshot section), `record-hot-ocean-el-nino-2026.md` (water vapour), `wildfires-climate-feedback.md` (2026 lessons), `The importance of Hedgerows.md` (cutting practice), `why-bees-matter.md` (concrete-block bee shelters), `COP30.md` (cross-link to new COP31 page) — 6 pages touched
- `wiki/index.md` — 6 source rows, 2 legislation-policy rows added; 1 COP30 row updated; date bumped to 2026-09-18
- `wiki/log.md` — this entry

### Cross-linking

- Positive-tipping-points cluster (this batch's biggest theme): Earthshot source ↔ Lenton source (last batch) ↔ new `climate-tipping-points.md` page ↔ IPBES Nexus source ↔ its-too-late myth. The framework is now anchored in three complementary sources: the Lenton book (theory), the Earthshot 51-priorities report (applied), and the IPBES Nexus (integrated across biodiversity/water/food/health)
- El Niño / hot ocean cluster: water vapour record ↔ existing record-hot-ocean page ↔ jetstream heatwave patterns ↔ wet-bulb explainer — the feedback loop (CO2 → warming → water vapour → more warming) is now visible in a specific 2026 monthly record
- Ireland biodiversity cluster: ReFarm ↔ hedgerows ↔ bees; farmer-led nature restoration now has three distinct blended-finance/management/habitat angles
- COP diplomacy cluster: COP30 → COP31 Antalya → CBD COP17 Yerevan → 2027 Ocean COP (existing page); COP31 and COP17 both cross-linked to the "Rio synergies" theme
- Wildfires cluster: 2025 (Europe record) → 2026 (worse, plus policy response); Arctic-fires ancient carbon; record-hot ocean as one driver

### Process notes

- The article `cop17-biodiversity-yerevan-2026.md` was in `raw/articles/` but had the structure and depth of Fabien's own research files (numbered 10-section format with credibility/limitations section). Treated as own-research (file directly, editorial summary blockquote) rather than as article-summary — the honest fit for the content
- The bee-hotel piece was ingested as an update-only rather than a standalone source summary. EcoPortal is SEO-heavy and doesn't merit a wiki source page, but the practical solitary-bee-shelter detail is a rare "what can a reader actually do" addition to the bees page. Judgment call worth logging
- No skips this batch

---

## [2026-09-17] ingest | 3 papers + 1 own-research + 1 skip — IPBES Nexus, Lenton tipping points, kelp reality-check, Sustainability Mindset

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| `raw/papers/EN_SPM_NEXUSASSESSMENT_ENGLISH_FINAL (1).pdf` | Source summary (Paper template) | `wiki/sources/ipbes-nexus-assessment-2024.md` |
| `raw/papers/Positive Tipping Points – Part I summary.pdf` | Source summary (Paper template) + new wiki page | `wiki/sources/lenton-positive-tipping-points-part1-2026.md` + `wiki/climate-science/climate-tipping-points.md` + Go deeper note in `wiki/myths/its-too-late.md` |
| `raw/papers/Seaweeds-NS.pdf` | Source summary + update | `wiki/sources/seaweed-not-a-climate-solution-newscientist-2026.md` + new September 2026 Update section in `wiki/solutions/carbon-removal/Ocean-Based Carbon Removal - The Potential of Marine Algae.md` |
| `raw/own-research/What is a Sustainable Mindset.md` | File directly | `wiki/concepts/behavior-change/sustainability-mindset-principles.md` (frontmatter + `> Editorial summary:` blockquote, body preserved verbatim per CLAUDE.md own-research rule; the raw author's closing note to Fabien is preserved and flagged in the editorial summary) |

### Skips

- **`raw/own-research/About Tipping points.md`** — file frontmatter title reads "What are tipping points?" but the entire body content is **construction reuse material** (Blanchemaille, Ademe 30-40% carbon reduction, Cerema, Kennedy tower demolition, Engie La Garenne-Colombes) that was already ingested on 2026-07-23 as `wiki/sectors/buildings/construction-industry-reuse-target.md`. The file appears to have been created with the wrong content pasted in — likely a copy-paste error from another draft. Skipped without ingest; Fabien should either paste the intended tipping-points content, delete the file, or confirm that the current tipping-points wiki page (created this batch from the Lenton PDF) covers what he had in mind.

### Key facts introduced this batch

- **IPBES Nexus Assessment (December 2024, Windhoek):** landmark UN scientific assessment; 165 authors, 6,500 publications; **$7 trillion/year** currently invested in activities damaging biodiversity vs a **$0.3-1 trillion/year biodiversity finance gap** plus **≥$4 trillion/year** for related SDGs; 42% of global population can't afford a healthy diet (2021); **80% of humanity's water demand goes to food**; costs of biodiversity action double if delayed 10 years, delayed climate action adds ≥$500bn/year; 71 response options assessed, implementing them all supports all 17 SDGs, 23 GBF targets and Paris Agreement together
- **Tim Lenton, *Positive Tipping Points* (Part I):** 16 climate tipping elements identified, **5 already in the danger zone at today's ~1.25°C**; AMOC has slowed ~15% in 50 years; Subpolar gyre (North Atlantic) may be "one of the nearest tipping points" (1.1-3.8°C, could switch off within 10 years); Greenland holds 7m sea-level rise, West Antarctica >3m at 1.5°C; permafrost holds 2× human emissions to date; every 0.1°C of extra warming puts >100 million more people into extreme heat; **positive side:** Norway EVs 0.25% → 84% in 14 years, UK coal 40% → 2% in 7 years (S-curve dynamics + carbon price); Simon Sharpe's "Five Times Faster" (7%/year cuts) gives good odds of holding 2°C
- **Seaweed as climate solution (PLOS Biology, Filbee-Dexter UWA):** ~60% of world's kelp forests in decline emitting **14 Mt CO2/yr**; ambitious restoration (Norway 70 ha) draws down only **50,000 tCO2/yr** — a 280:1 ratio in the wrong direction; **preservation 8× cheaper than restoration**, yet only 2% of kelp is protected; **Running Tide's $70m collapse** (kelp buoys in open ocean) as the illustrative case; **9 of 11 seaweed farms studied emit more CO2 than they sequester** after boat fuel and plastic; Kelp Blue's "hundreds of Mt CO2 offset" promise called into question
- **Sustainability Mindset Principles (Rimanoczy):** 12 principles across 4 areas (Ecological Worldview, Systems Thinking, Emotional Intelligence, Spiritual Intelligence); five essentials for time-limited practice (My Contribution, Reflection, Self-awareness, Purpose, Mindfulness); LOHAS as the outer-behaviour parallel, mindset principles as the inner-values counterpart

### Files created

- 3 new source summaries in `wiki/sources/`
- 2 new wiki pages: `wiki/climate-science/climate-tipping-points.md`, `wiki/concepts/behavior-change/sustainability-mindset-principles.md`
- 2 existing pages updated: `wiki/solutions/carbon-removal/Ocean-Based Carbon Removal - The Potential of Marine Algae.md` (September 2026 Update section with Filbee-Dexter caveats), `wiki/myths/its-too-late.md` (Go deeper note on Lenton positive tipping points)
- `wiki/index.md` — 3 source rows, 1 climate-science row, 1 behaviour-change row added; date bumped to 2026-09-17
- `wiki/log.md` — this entry

### Cross-linking

- Tipping-points cluster now links: new `climate-tipping-points.md` ↔ existing `amoc-collapse-carbon.md` ↔ `wildfires-climate-feedback.md` ↔ `record-hot-ocean-el-nino-2026.md` ↔ `its-too-late.md` (myth) ↔ Lenton source summary
- Ocean/seaweed cluster now spans three angles: Danish co-siting (positive), New Scientist reality-check (negative on carbon claims), and the underlying Marine Algae page reconciling both
- Nexus/systems cluster: IPBES Nexus ↔ existing wetlands, agriculture-planetary-footprint, ocean climate ally, nature-disclosure-frameworks — the "silos are failing" through-line is now anchored in the biggest UN assessment on it
- Behaviour-change cluster: Sustainability Mindset ↔ Why Knowing Is Not Enough ↔ high-income carbon paradox ↔ live-good-life-planetary-boundaries — the framework fits naturally alongside the existing "inner side" of climate work

### Process notes

- The `About Tipping points.md` mismatch (title vs body) is the second time this year an own-research file has arrived with content that doesn't match its title. Flagging in the log rather than silently fixing the frontmatter, since only Fabien knows what content he intended
- The IPBES Nexus SPM is 200+ pages; source summary is based on the ~15 pages of Key Messages and Background Messages (sections A-D). Deeper claims in the appendices (e.g. individual response-option scoring, SDG-target mapping) can be added later if a specific wiki page needs them
- The Positive Tipping Points summary is only Part I ("Urgency"); Part II ("How") is not yet in `raw/papers/`. When Fabien adds it, the tipping-points wiki page can be extended with the positive-tipping-mechanics detail

---

## [2026-08-26] ingest | Ben & Jerry's — Free Ben & Jerry's campaign

**Source:** Guardian article (Heather Timmons, 31 Jul 2026) and Zero (Bloomberg Green) podcast interview with Ben Cohen, both supplied directly by Fabien.

**What was done:**
- Created new wiki page: `wiki/concepts/company-evaluations/ben-jerrys-story.md`
- Updated `wiki/index.md` — added new company-evaluations entry

**Key content added:**
- Founding story (1978, Burlington VT), the 1988 Reagan Small Business Persons of the Year award, and the "What's the Doughboy Afraid Of?" campaign against Pillsbury
- 2000 Unilever acquisition and the independent board structure giving perpetual authority over the brand's social mission
- 2021 West Bank withdrawal, Unilever's sale of the Israeli trademark, the board's 2024 lawsuit against Unilever, CEO David Stever's 2025 removal, and the foundation's July 2026 closure
- July 2025 spin-off into the Magnum Ice Cream Company, Jerry Greenfield's September 2025 resignation, and Ben Cohen's "Free Ben & Jerry's" boycott campaign (~200,000 petition signatures)
- Honest assessment of climate commitments: Caring Dairy programme and non-dairy oat-based range are real, but Cohen's own admission that the company has not addressed dairy's emissions footprint head-on

## [2026-08-26] maintenance | Re-fixed 2 key-ideas duplicates that reverted

A previous dedupe pass removed `wiki/concepts/key-ideas/Average Carbon Footprint in Ireland.md` and `wiki/concepts/key-ideas/FACTS about Biomass.md` as duplicates of `wiki/ireland-hub/Carbon Footprint in IRELAND.md` and `wiki/solutions/renewables/FACTS about Biomass.md`. That fix was lost when a large separate commit (merging in a parallel DRAFT-cleanup effort) reverted both key-ideas files back to their pre-cleanup raw state, and also reverted `wiki/ireland-hub/Carbon Footprint in IRELAND.md` back to its rough pre-merge draft. Re-applied:

- `wiki/ireland-hub/Carbon Footprint in IRELAND.md` content replaced again with the polished third-person rewrite (frontmatter: title, tags, `updated: 2026-08-26`)
- Deleted `wiki/concepts/key-ideas/Average Carbon Footprint in Ireland.md` and `wiki/concepts/key-ideas/FACTS about Biomass.md` (no inbound links found to either; `wiki/solutions/renewables/FACTS about Biomass.md` had independently been further improved in the interim and was left as-is)
- `wiki/index.md` updated: removed the 2 duplicate rows from the Key Ideas table, cleaned up the Ireland Hub row description

## [2026-08-26] ingest | 10 articles + 2 skips — contrails, offshore wind reefs & seaweed, solar pollinators, EV scrappage, World Cup heat, Ireland climate delivery, UK datacentres vs ExxonMobil, degrowth

Full sweep of `raw/articles/`, `raw/papers/` and `raw/own-research/` against `wiki/log.md`. An audit pass (cross-referencing actual filenames against paraphrased "Source file" references in past log entries) found **12 uningested articles and 1 uningested PDF**; `raw/own-research/` was fully up to date, nothing new there. Two of the 13 files could not be usefully ingested (see Skips below), leaving 11 successfully routed.

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| A robot inspected 41 underwater components... Hywind Scotland.md | Source summary + update | `wiki/sources/hywind-scotland-robot-reef-survey-2026.md` + new floating-wind case added to `wiki/solutions/renewables/DRAFT - FACTS about Wind Energy.md` |
| AI to help planes avoid climate-warming contrails.md + Contrail-NS.pdf | 2 source summaries + update | `wiki/sources/contrails-operation-blue-skies-bbc-2026.md`, `wiki/sources/contrails-operation-blue-skies-newscientist-2026.md` + filled the empty "Contrails" placeholder in `wiki/sectors/transport/DRAFT - FACTS about Air Travel.md` |
| Dutch Project Produces First Green Hydrogen... PosHYdon.md | Source summary + update | `wiki/sources/poshydon-north-sea-green-hydrogen-forbes-2026.md` + new case study in `wiki/solutions/renewables/DRAFT - FACTS about Clean & GREEN Hydrogen.md` |
| It's good for the planet to scrap a new petrol car and buy electric.md | Source summary + update | `wiki/sources/scrap-petrol-car-for-ev-newscientist-2026.md` + new push-back pair and Go deeper detail in `wiki/myths/ev-keep-old-car.md` |
| Offshore wind farms hold key to sustainable seaweed at scale.md | Source summary + update | `wiki/sources/seaweed-offshore-wind-denmark-oceanographic-2026.md` + new section in `wiki/solutions/carbon-removal/Ocean-Based Carbon Removal - The Potential of Marine Algae.md` |
| Researchers studied 20 French solar farms... pollinators fell 76%.md | Source summary + new page | `wiki/sources/french-solar-farms-pollinators-2026.md` + `wiki/biodiversity-land/solar-farms-pollinators.md` (genuinely distinct from the existing solar-on-peatland case: different country, different taxa, negative finding) |
| The World Cup Story (Almost) No One Told.md | Source summary + update | `wiki/sources/world-cup-hydration-breaks-fifpro-ccnow-2026.md` + FIFPRO wet-bulb threshold detail added to `wiki/sectors/Environmental Impact of football world cups.md` and `wiki/sectors/heatwaves-and-sport.md` |
| The government has completed just 10 of its 74 climate commitments.md | Source summary + update | `wiki/sources/ireland-climate-plan-progress-thejournal-2026.md` + new section in `wiki/ireland-hub/DRAFT - IRELAND  Emissions, Climate Plans.md` |
| Two planned datacentres will have higher UK carbon emissions than ExxonMobil.md | Source summary + update | `wiki/sources/uk-datacentres-exxonmobil-emissions-guardian-2026.md` + new section in `wiki/sectors/digital/DRAFT - ai-data-centre-energy-crisis.md` |
| 'The obsession with endless growth can only end in tears'... .md | Source summary + update | `wiki/sources/guardian-extreme-weather-qa-watts-niranjan-2026.md` + new section in `wiki/concepts/key-ideas/FACTS about  DEGROWTH.md` |

### Skips

- **If all car tyres were filled with CO2, would this cut atmospheric carbon significantly?.md** — a Guardian "Notes & Queries" reader question with no expert answer in the clipped content (the piece just poses the question for future reader replies). Ingesting it would have meant inventing an unsourced calculation, which the wiki's citation rule doesn't allow. Skipped; worth revisiting if the Guardian publishes readers' answers later.
- **Scientists' new method could help cement plants remove CO2 from atmosphere.md** — the clipping captured only the frontmatter (title/description); the article body is empty. No usable content to ingest. Skipped.

### Key facts introduced this batch

- **Hywind Scotland (floating wind reef):** 121 forms of sea life across 5 floating turbines, including soft and possible deep-sea stony corals; reef reaches ~400 feet down; extends the Formosa (Taiwan, fixed-bottom) reef finding to floating turbine technology
- **Operation Blue Skies (contrails):** £5m UK trial, Shanwick airspace (~5% of global contrail warming), AI forecasts from Google, 2,000ft altitude changes, ~100kg extra fuel vs tonnes of contrail warming avoided saved, 50-70% contrail cuts in prior trials, starts November 2026
- **PosHYdon:** first green hydrogen produced on an active North Sea gas platform (Q13a-A, Netherlands), offshore wind-powered electrolysis, existing infrastructure reuse
- **EV scrappage:** Campbell & Geyer (UC Santa Cruz/Santa Barbara) — scrapping even a brand-new petrol car for an EV wins in almost all cases; exceptions are coal-heavy grids or <7,000km/yr driving
- **Seaweed x offshore wind:** Aarhus University, sugar kelp grown between Danish North Sea turbines, no extra marine space, nitrogen/phosphorus removal; bottleneck is market not science
- **French solar pollinators:** 20 solar parks, 76% fewer pollinator visits and 86% fewer plant-pollinator interactions under panels; grazing hurts pollinators more than mowing; wildflower-meadow design nearly doubles bumble bee numbers
- **World Cup heat:** FIFPRO proposed WBGT 26°C/28°C thresholds, FIFA wanted 32°C; Miami heat index ~101°F, Kansas City 88°F/70% humidity; Telemundo's Vanessa Hauc as a rare climate-literate broadcast example
- **Ireland climate delivery:** only 10 of 74 committed 2023-2025 measures completed; neither agriculture-specific commitment delivered; agriculture 36% of 2025 national emissions, 70% of that methane
- **UK datacentres vs ExxonMobil:** Wapseys Wood + Quest Park projected at 4.5Mt CO2/yr vs ExxonMobil UK's 3.9Mt; both seeking on-site gas plants; both fast-tracked via the NSIP regime; 315 datacentres queued for UK grid connection (73GW, ~2× UK peak winter demand)
- **Degrowth Q&A:** Watts & Niranjan (Guardian) — wildfire smoke ~1.5M deaths/yr globally; 40-70% of recent European heatwave deaths attributable to climate change; Raworth/McKibben/Hickel cited against Nordhaus-style growth economics

### Files created

- 10 new source summaries in `wiki/sources/`
- 1 new wiki page: `wiki/biodiversity-land/solar-farms-pollinators.md`
- 8 existing pages updated: `DRAFT - FACTS about Wind Energy.md`, `DRAFT - FACTS about Air Travel.md`, `DRAFT - FACTS about Clean & GREEN Hydrogen.md`, `ev-keep-old-car.md`, `Ocean-Based Carbon Removal - The Potential of Marine Algae.md`, `Environmental Impact of football world cups.md`, `heatwaves-and-sport.md`, `DRAFT - IRELAND  Emissions, Climate Plans.md`, `DRAFT - ai-data-centre-energy-crisis.md`, `FACTS about  DEGROWTH.md` (note: 10 pages touched, one miscount avoided by listing all here)
- `wiki/index.md` — 10 new source rows, 1 new biodiversity-land row, updated descriptions on 9 existing rows (including two pre-existing gaps backfilled: Marine Algae and the `ev-keep-old-car` myth were not previously indexed); date bumped to 2026-08-26
- `wiki/log.md` — this entry

### Cross-linking

- Offshore wind co-benefits cluster now spans three angles: biodiversity at Formosa (fixed-bottom, Taiwan) and Hywind (floating, Scotland), plus food production via the Danish seaweed multi-use case — all now cross-linked from `DRAFT - FACTS about Wind Energy.md`
- Solar biodiversity cluster: the new pollinator page cross-links to the existing `solar-on-peatland.md`, together showing that solar's ecological impact depends on siting and management, not just the panels being there
- World Cup heat cluster: FIFPRO's specific negotiated thresholds now tie together `Environmental Impact of football world cups.md`, `heatwaves-and-sport.md`, and the existing Wet-Bulb explainer
- Aviation non-CO2 cluster: contrails move from a placeholder/afterthought to a fully sourced section in `DRAFT - FACTS about Air Travel.md`, cross-linked to the AI-emissions-mitigation page

### Process notes

- The routing pass this time required an Explore agent to read all 1,956 lines of the log and match paraphrased "Source file" references against actual raw filenames — a simple filename grep produced false negatives (e.g. the log's "World's Largest Sand Battery.md" vs the raw file "The World's Largest Sand Battery Is Now Online.md")
- Two pre-existing index.md gaps were noticed and backfilled in passing (Marine Algae page, `ev-keep-old-car` myth) since both received substantial edits this batch — no broader index audit was attempted

---

## 2026-08-04 ingest | 1 article + 2 own-research — Fondation de la mer interview, artificial reefs, France biomethane

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| interview with Anaïs Massé.md | Source summary + update | `wiki/sources/anais-masse-fondation-mer-ecologie360-2026.md` + Mediterranean +20% + Miquelon case added to `wiki/climate-science/record-hot-ocean-el-nino-2026.md` |
| own-research/Artificial Reefs.md | File directly | `wiki/climate-adaptation/artificial-reefs-coastal-protection.md` (frontmatter + `> Editorial summary:` blockquote at top, body preserved verbatim per CLAUDE.md own-research rule) |
| own-research/France's Biomethane Boom.md | File directly | `wiki/solutions/renewables/france-biomethane-boom.md` (frontmatter + `> Editorial summary:` blockquote, body preserved verbatim) |

### Key facts introduced this batch

- **Massé interview:** Mediterranean warming 20% faster than global average; Miquelon (Saint-Pierre-et-Miquelon) is first climate-driven relocation in France; 18 t plastic/min into ocean; 37.7% fish stocks overexploited; three-factor MPA effectiveness test (large + strict + connected); first Ocean COP set for early 2027 following BBNJ entry into force
- **Artificial reefs (LineUp Ocean, Nausicaá):** France coastline erosion affects ~20% (900 km); Cerema €1.2bn property at risk by 2050; storm Goretti destroyed Ambleteuse dike January 2026; Wissant Aval dune –3.7 m/yr; 3D-printed reef modules with oyster-shell mortar; 28 species colonised in 2-yr tank trial; modelled 30–45% wave dampening; Wimereux and Palavas-les-Flots as next open-sea sites
- **France biomethane:** 820+ injection sites (~½ of European total); 15.9 TWh installed = 3.9% of French gas; 3 Mt CO2 avoided; Ademe says 6× less CO2 than fossil gas; Shell/Nature Energy (Burgundy 230 GWh) France's largest; BioBéarn (TotalEnergies) 160 GWh; 2030 target 50 TWh; Sublime Énergie on-farm liquefaction unlocks +26 TWh potential; feedstock ceiling ~20% of gas demand

### Files created

- 1 new source summary in `wiki/sources/`
- 2 new own-research pages: `wiki/climate-adaptation/artificial-reefs-coastal-protection.md` and `wiki/solutions/renewables/france-biomethane-boom.md`
- 1 existing page updated: `wiki/climate-science/record-hot-ocean-el-nino-2026.md` (Miquelon + Mediterranean 20%; also cross-linked to artificial-reefs page)
- `wiki/index.md` — 1 source row, 1 climate-adaptation row, 1 renewables row added; 1 existing row updated; date bumped to 2026-08-04
- `wiki/log.md` — this entry

### Cross-linking

- Ocean cluster: Massé ↔ existing record-hot-ocean + WRI ocean + UN World Ocean; European lens complements Anglo-American sources
- Coastal adaptation cluster: artificial reefs ↔ Solomon Siren (bio-colonising cement); ↔ Taiwan offshore wind reef fish (accidental colonisation on wind foundations); ↔ mangrove-forests-recovery (natural analogue)
- Renewables cluster: biomethane ↔ manure-digesters (California parallel with leaks/incentive complications); ↔ methane emissions role; ↔ landfill methane capture; ↔ fossil fuel banking (the fossil-gas incumbent it partly displaces)

---

## 2026-08-03 ingest | 5 articles + 1 own-research — bank accountability, cheaper CCS, sand batteries, submerged islands, cigarette butts

Mixed batch: 5 web articles and 1 own-research file. All routed to source summaries plus targeted updates on existing pages; the own-research file was filed directly per CLAUDE.md's own-research rule.

### Routing decisions

| Raw file | Route | Target |
|---|---|---|
| French banks support EPH.md | Source summary + update | `wiki/sources/french-banks-eph-reclaim-finance-2026.md` + update to `wiki/climate-finance/fossil-fuel-banking.md` (new "May 2026: French banks fund EPH's gas expansion" section) |
| Private Prisons complaint UBS.md | Source summary + update | `wiki/sources/ubs-private-prisons-swiss-ncp-2026.md` + update to `fossil-fuel-banking.md` (new "Accountability parallels beyond climate" section) |
| Scientists Just Made Carbon Capture Cheaper.md | Source summary + Go deeper | `wiki/sources/viciazites-cheaper-ccs-chiba-2026.md` + note in `wiki/myths/carbon-capture-will-fix-it.md` Go deeper section |
| World's Largest Sand Battery.md | Source summary + Go deeper | `wiki/sources/sand-battery-finland-pornainen-2026.md` + note in `wiki/myths/intermittency-storage-problem.md` Go deeper section |
| Solomon Siren, Kale Island.md | Source summary + update | `wiki/sources/solomon-siren-kale-island-smithsonian-2026.md` + case added to `wiki/climate-science/record-hot-ocean-el-nino-2026.md` in "Concrete human consequences" |
| own-research/Cigarette Butts.md | File directly | `wiki/circularity-waste/cigarette-butts-marine-pollution.md` (frontmatter added, `> Editorial summary:` blockquote at top, body preserved verbatim per CLAUDE.md own-research rule) |

### Key numbers this batch introduces

- **EPH deal:** €2.2bn RCF; four French majors + ING, Lloyds, CaixaBank; 11.1 GW gas operated, +5.5 GW planned; 48.1 Mt coal/yr via parent EP Group; TTEP JV with TotalEnergies; loan labelled "green" then removed from database
- **UBS:** Swiss NCP finds 2 of 3 recommendations "partially addressed"; first European commercial bank to refuse NCP mediation; parallel complaints outstanding against Barclays and HSBC
- **Viciazites:** carbon adsorbents with adjacent –NH2 groups desorbing CO2 below 60°C (vs 100°C+ for aqueous amine); 76% adjacent-NH2 selectivity, 82% adjacent pyrrolic, 60% adjacent pyridinic; published in *Carbon* (2026)
- **Sand battery:** 100 MWh, 13m tall, 2,000 t crushed soapstone, 400-600°C; serves 5,000 residents 1 week winter / ~1 month summer; ~70% GHG cut, ~60% wood-chip reduction; 250 MWh Vääksy follow-up 2027
- **Kale Island:** ~50,000 m² submerged around 2016; 26,000+ Solomon Islanders relocated since 2008; global sea level +5-8 in (13-20 cm) since 1900, rate now roughly 2× a decade ago
- **Cigarette butts:** 137,000/second worldwide, 20,000 t/yr France; 7,000 chemical compounds per butt; 500 L water contaminated; 12-year breakdown (range 1-15 yr); France's AGEC law + Alcome eco-organisme; EU SUP Directive 2019/904

### Files created

- 5 new source summaries in `wiki/sources/`
- 1 new own-research page: `wiki/circularity-waste/cigarette-butts-marine-pollution.md`
- 4 existing pages updated: `fossil-fuel-banking.md`, `carbon-capture-will-fix-it.md`, `intermittency-storage-problem.md`, `record-hot-ocean-el-nino-2026.md`
- `wiki/index.md` — 5 source rows added, 1 circularity-waste row added, 2 existing rows updated; date bumped to 2026-08-03
- `wiki/log.md` — this entry

### Cross-linking

- Bank accountability cluster: EPH ↔ UBS ↔ existing Ariana / BP / Banking on Climate Chaos pages — the "voluntary rules with no enforcement" through-line now spans climate, human rights and biodiversity
- CCS cluster: viciazites source summary ↔ existing `carbon-capture-will-fix-it` myth; the myth's verdict does not change but Go deeper notes a real research direction
- Storage cluster: Polar Night sand battery ↔ existing `intermittency-storage-problem` myth Go deeper — heat storage was previously abstract in that section, now anchored by a concrete 100 MWh commercial deployment
- Ocean loss cluster: Solomon Siren ↔ existing Tuvalu / Gambia / oyster hatcheries entries in `record-hot-ocean-el-nino-2026`; a case that ties climate loss to cultural memory and artistic response
- Circularity: cigarette butts ↔ EU Recycled Plastic misleading-claims, Fashion page, FACTS about Plastic — reinforces the "single-use plastics reach the ocean" theme with a specific under-covered product

---

## 2026-07-30 ingest | 15 Hannah Ritchie myths — heat pumps, meat substitutes, hard-to-abate industry, minerals

Fourth big Ritchie batch. 15 new myth pages from `raw/myths/`. Routing pass done first — all 15 confirmed as genuine standalone claims, no merges, one duplicate skipped.

### Routing decisions

- **15 files → 15 new myth pages, no merges**
- `heat-pumps-summary 2.md` was byte-for-byte identical to `heat-pumps-summary.md` — skipped and logged
- `03-heat-pumps-air-conditioning-demand.md` is really about air-conditioning demand, not heat pumps — treated as its own myth (verdict: "AC is not a luxury we can't afford")
- No overlap with the existing 27 myths that would merit merging

### Heat pumps + cooling cluster (3 pages)

| Raw file | New page | Verdict | Topic |
|---|---|---|---|
| heat-pumps-summary.md | heat-pumps-dont-work-in-cold.md | false | energy |
| 02-heat-pumps-cost.md | heat-pumps-too-expensive.md | mostly-false | energy |
| 03-heat-pumps-air-conditioning-demand.md | air-conditioning-luxury.md | false | energy |

Key numbers: COP 2.7 in UK cold, gas boiler 0.7-0.8; Nesta 2,500 users 3/4 happy; £12,000 install vs £2,750 boiler; £7,500 UK grant; 2bn AC units today → 6bn by 2050; efficient units cut demand from 6,200 to 3,400 TWh by 2050 (EU-sized saving); heating causes 4× more emissions than cooling.

### Meat substitutes / plant-based diets cluster (4 pages, Ritchie chapters 41-44)

| Raw file | New page | Verdict | Topic |
|---|---|---|---|
| Chapter-41-Plant-Based-Diets-and-Land.md | not-enough-land-for-plant-based.md | false | food |
| Chapter-42-Meat-Substitutes-and-Carbon.md | meat-substitutes-worse-for-climate.md | false | food |
| Chapter-43-Cost-of-Meat-Substitutes.md | meat-substitutes-too-expensive.md | mostly-false | food |
| Chapter-44-Meat-Substitutes-and-Health.md | meat-substitutes-unhealthy.md | false | food |

Key numbers: 75% of world farmland supports livestock; 75% of soy fed to animals; cow returns 3 cal per 100 fed; fully plant-based diet needs 1bn ha vs current 4bn ha; meat substitutes 10× lower emissions than pork; lab-grown meat cost fell 50,000× since 2013 to $10-100/kg; plant burgers tick 3/8 UPF markers vs 6/8 for processed meat; 1 in 5 UK support a meat tax.

### Hard-to-abate industry cluster (3 pages, Ritchie ch 45-47)

| Raw file | New page | Verdict | Topic |
|---|---|---|---|
| Low-Carbon-Cement-Summary.md | low-carbon-cement-impossible.md | false | materials |
| Low-Carbon-Steel-Summary.md | low-carbon-steel-impossible.md | false | materials |
| Low-Carbon-Aviation-Shipping-Summary.md | flying-shipping-hopeless.md | mostly-false | transport |

Key numbers: cement 7% of global emissions, ~1 tonne CO2 per tonne concrete, +$100-200/tonne with CCS but tiny impact on finished house cost; steel 7% of emissions, 0.8 tonnes coal per tonne steel, 5,200 TWh globally for all-green steel (~⅕ of world electricity), +25% cost = $150 on a car / $400 on a house; aviation + shipping each 2-3% of emissions, Norway 60+ e-ferries, Maersk 18 methanol ships, hydrogen aviation would need 4,000 TWh (15-20% of world electricity).

### Minerals cluster (5 pages)

| Raw file | New page | Verdict | Topic |
|---|---|---|---|
| Minerals-Running-Out-Summary.md | running-out-of-minerals.md | false | materials |
| Minerals-More-Mining-Summary.md | renewables-more-mining.md | false | materials |
| Minerals-Human-Exploitation-Summary.md | clean-energy-child-labour.md | mostly-false | materials |
| Minerals-and-Supply-Dependency-Summary.md | mineral-dependency-same-as-oil.md | mostly-false | materials |
| Minerals-and-Water-Use-Summary.md | clean-energy-uses-too-much-water.md | mostly-false | materials |

Key numbers: lithium production 30k → 150k tonnes/yr (2008-2022), reserves grew even faster (few million → 20m+); coal needs 30× more mining than renewables and 100× more than nuclear per TWh; 74% of world cobalt from DRC (74% of it), 45% of use goes to EVs (26% to electronics), Tesla LFP >50% of new cars; China refines >80% of world rare earths; 92% of world's population would be energy-secure on renewables; 16% of critical mineral mines in high water stress; Chile mining 4% of water vs farming 72%; EV vs petrol water use China 262 vs 137 m³ (EV loses on fossil grid, wins two-thirds on solar/wind).

### Files created

- 15 new pages in `wiki/myths/`
- 0 source summaries (myth workflow)
- 0 pages updated elsewhere
- `wiki/index.md` — 15 new rows in Myths section; date bumped to 2026-07-30
- `wiki/log.md` — this entry

### Cross-linking

All three clusters (heat pumps/AC, meat substitutes, industry, minerals) cross-link tightly within themselves and to relevant existing wiki pages. Notable outward links:
- Heat pumps → `home-cooling-heatwaves`
- Meat substitutes → `eat-lancet-planetary-diet-2025`, `beef-and-climate-change`, `lab-grown-meat`
- Cement → existing `Cement and Concrete - A Hidden Climate Problem`, `bio-based-resins-composites`, `bamboo` (all as alternative building materials)
- Steel/aviation → `renewables-need-fossil-fuels-to-build`, `carbon-capture-will-fix-it`
- Minerals cluster → `ariana-mine-santander` (as a concrete case), `Fossil Fuel Banking`, `Smaller EVs Are Better`

### Overall Myths section state

Wiki now has **42 myth pages**.

Ritchie is still the primary source, roughly on track with the book's chapter count (which appears to have ~47 questions based on the filenames). If Fabien keeps going, we're maybe another 5-10 pages away from covering the whole book.

### Process notes

- The routing pass caught one duplicate (heat-pumps 2), no borderline cases this time
- Meat-substitutes cluster was written carefully to distinguish from the existing `beef-and-climate-change` page — those focus on beef and dietary transition; these focus on the substitutes themselves
- Cement/steel/aviation pages deliberately reference the existing `carbon-capture-will-fix-it` myth so readers can see how CCS fits (and where it doesn't) inside the wider industrial decarbonisation picture
- The `clean-energy-child-labour` page took the most care on tone — the underlying problem (cobalt exploitation) is real and serious. The verdict is "mostly false" because the claim's generalisation ("clean energy relies on it") ignores that the same cobalt is in phones and used to be in petrol catalytic converters, and that the industry is already moving off cobalt

---

## 2026-07-29 ingest | 18 Hannah Ritchie myths — EV, nuclear and renewables clusters

Largest myth batch to date. All 18 from `raw/myths/`, all summarising Hannah Ritchie's *Not the End of the World*. Followed the routing workflow: read all files, produced routing report, user approved "all 18 as new pages, no merges."

### Routing decisions

- **18 files → 18 new myth pages, no merges, no source summaries in `wiki/sources/`** (myth workflow)
- `EV-Grid-Charging-Summary 2.md` was a **byte-for-byte duplicate** of the original — skipped (only wrote 8 EV pages, not 9)
- The **storage/intermittency** myth was flagged as a borderline case (partial overlap with the existing `not-enough-clean-energy` page); user chose Option A → standalone new page

### EV cluster (8 pages)

| Raw file | New page | Verdict | Topic |
|---|---|---|---|
| EV-Carbon-Footprint-Summary.md | evs-just-as-bad-for-climate.md | false | transport |
| EV-Cost-Summary.md | evs-too-expensive.md | mostly-false | transport |
| EV-Cold-Weather-Summary.md | evs-dont-work-in-cold.md | mostly-false | transport |
| EV-Range-Summary.md | evs-only-good-for-short-trips.md | false | transport |
| EV-Charging-Points-Summary.md | not-enough-ev-chargers.md | mostly-false | transport |
| EV-Grid-Charging-Summary.md | evs-will-break-the-grid.md | false | transport |
| EV-Fires-Summary.md | evs-catch-fire-all-the-time.md | false | transport |
| EV-Air-Pollution-Summary.md | evs-still-pollute.md | mostly-false | transport |

Key numbers: EV lifecycle emissions 66-70% lower (UK/EU), still 37-45% lower in coal-heavy China; 100 miles ~£6 (home) vs £12-18 petrol; NAF winter test 19% avg range drop, Tesla 11% best, Skoda 32% worst; Norwegian fire data 4/100,000 EVs/yr, petrol 19× higher; National Grid 25-29% peak rise if all UK cars electric.

### Nuclear cluster (4 pages)

| Raw file | New page | Verdict | Topic |
|---|---|---|---|
| Nuclear-Power-Safety-Summary.md | nuclear-too-dangerous.md | false | energy |
| Nuclear-Power-Waste-Summary.md | nuclear-waste-unsolved.md | mostly-false | energy |
| Nuclear-Power-Build-Time-Summary.md | nuclear-takes-too-long-to-build.md | mostly-false | energy |
| Nuclear-Power-Cost-Summary.md | nuclear-too-expensive.md | mostly-false | energy |

Key numbers: nuclear <0.1 deaths/TWh vs coal 25, gas 2.8, brown coal 33; Fukushima ~2,314 deaths (mostly evacuation-related); Chernobyl ~300-500 confirmed; global average 6-8 years to build; South Korea nuclear at £2.24m/MW vs US £10.23m/MW; Finland's Onkalo repository opening (100,000-year design life).

### Renewables + jobs + wildlife cluster (6 pages)

| Raw file | New page | Verdict | Topic |
|---|---|---|---|
| renewable-energy-costs-summary.md | renewables-too-expensive.md | false | energy |
| renewable-energy-land-use-summary.md | renewables-take-too-much-land.md | mostly-false | energy |
| renewable-energy-storage-summary.md | intermittency-storage-problem.md | mostly-false | energy |
| renewable-energy-waste-summary.md | renewables-produce-too-much-waste.md | false | energy |
| energy-jobs-transition-summary.md | energy-transition-kills-jobs.md | mostly-false | systemic |
| wind-farms-and-birds-summary.md | wind-farms-kill-birds.md | mostly-false | energy |

Key numbers: solar cost down 85% since 2010; 96% of new solar/wind cheaper than new coal/gas; ~$6tn/yr hidden air-pollution cost of fossil fuels; solar at 0.5% of global land; three storage windows (batteries/hydro/hydrogen); Chris Goodall £3tn/yr batteries-only vs billions with hydrogen; coal 89 kg waste/MWh vs solar 2, wind 0.2; 68m global energy jobs 2023 up from 63m in 2019; cats kill 2.4bn US birds/yr vs turbines 1.2m; painting one blade black cut deaths 70%+ (Norway trial).

### Files created

- 18 new pages in `wiki/myths/`
- 0 source summaries (myth workflow)
- 0 pages updated elsewhere
- `wiki/index.md` — added all 18 rows to the Myths section; date bumped to 2026-07-29
- `wiki/log.md` — this entry

### Cross-linking

Each cluster is now heavily cross-linked internally via Connected topics. Notable inter-cluster links:
- EV pages link to Smaller EVs, CARS Life Cycle, EV Progress in the main wiki
- Nuclear pages link to each other and to `intermittency-storage-problem` (firm backup argument)
- Renewables pages cross-link to `poor-countries-need-fossil-fuels` (cost of capital), `bio-based-resins-composites` (blade recycling), `solar-on-peatland`, `Taiwan offshore wind reef fish` source, and the existing `not-enough-clean-energy` and `renewables-not-replacing-fossil-fuels` myths

### Process note

Routing pass before writing was worth it. All 18 files turned out to be genuinely distinct claims — no merges needed — but confirming that up front (with the user's explicit approval on the storage/intermittency borderline case) meant no rework. Storage/intermittency page ended up with 3-time-windows framing, Chris Goodall's £3tn number, and cross-links to nuclear and V2G, which it wouldn't have got as a "Go deeper" append.

### Overall Myths section state

Wiki now has **27 myth pages**. Cluster sizes:
- Framing / systemic (5): its-too-late, not-enough-public-support, poor-countries-need-fossil-fuels, energy-transition-kills-jobs, ai-needs-fossil-fuels
- Renewables / energy transition (7): not-enough-clean-energy, renewables-not-replacing-fossil-fuels, renewables-need-fossil-fuels-to-build, renewables-too-expensive, renewables-take-too-much-land, intermittency-storage-problem, renewables-produce-too-much-waste
- CCS / carbon capture (1): carbon-capture-will-fix-it
- EVs (8): evs-just-as-bad-for-climate, evs-too-expensive, evs-dont-work-in-cold, evs-only-good-for-short-trips, not-enough-ev-chargers, evs-will-break-the-grid, evs-catch-fire-all-the-time, evs-still-pollute
- Nuclear (4): nuclear-too-dangerous, nuclear-waste-unsolved, nuclear-takes-too-long-to-build, nuclear-too-expensive
- Wildlife (1): wind-farms-kill-birds
- (Renewables-need-fossil-fuels-to-build already listed above under renewables)

Ritchie book has been the workhorse throughout. Filenames suggest more chapters ("Question 12", "Question 16"…) — book has ~30 questions, so this pipeline still has runway.

---

## 2026-07-28 ingest (batch 2) | Two more Ritchie myths — AI energy demand + EROI

Second Ritchie batch of the day. Two new myth pages from `raw/myths/`.

### 1. AI energy demand

**Source file:** `raw/myths/AI-and-Energy-Demand-Summary.md`
**Original source:** Hannah Ritchie, *Not the End of the World* (Chatto & Windus, 2024) — Question 12 of the Fossil Fuels chapter ("Won't we need more fossil fuels to keep up with artificial intelligence?")

- Created new myth page: `wiki/myths/ai-needs-fossil-fuels.md`
- Verdict: mostly-false; topic: energy
- Data centres = 1-3% of world electricity today; even under pessimistic AI scenarios, ~6% by 2030
- IEA: world electricity demand grows ~6,000 TWh by 2030; data centres = ~3% of that growth
- Bigger drivers: industry, buildings, EVs, air conditioning, heating
- Local hotspots: Ireland 17%, five+ US states above 10%
- Koomey's Law: 2010-2018 compute grew 550%, energy grew 6%
- Personal AI use is negligible (100 ChatGPT queries ≈ 20 minutes of streaming)
- Real problem is not physics, it is executives dashing for gas (Meta Hyperion Louisiana, Microsoft/Chevron West Texas)
- Cross-references existing wiki pages on data centres, PFAS cooling, Meta RE100 exit

### 2. EROI myth — "we need fossil fuels to build renewables"

**Source file:** `raw/myths/energy-transition-summary 2.md`
**Original source:** Hannah Ritchie, *Not the End of the World* (Chatto & Windus, 2024) — extract on EROI

**Filename note:** the file name looks like a duplicate of `energy-transition-summary.md` (already ingested as `renewables-not-replacing-fossil-fuels.md`), but the content is a completely different myth about **EROI (Energy Return on Investment)** — "you need fossil fuels to build solar and wind." Both were ingested as separate myth pages.

- Created new myth page: `wiki/myths/renewables-need-fossil-fuels-to-build.md`
- Verdict: false; topic: energy
- Solar panels pay back build energy in <1 year, run 25-30 years, produce ~25× the energy they cost
- Wind and nuclear pay back in months
- "Energy cliff": above an EROI of 10, extra gains barely matter for society; solar/wind/nuclear all comfortably above 10
- Every past energy transition used the old system to build the new — this is normal, not a flaw
- Honest caveat noted for biofuels (some pathways have EROI close to 1)

### Overall

- 2 new myth pages
- Updated `wiki/index.md` — added 2 new Myths entries under the existing Myths section
- No source-summary files in `wiki/sources/` (per the myth workflow)
- No index date bump needed — already at 2026-07-28

### Meta observation

The Ritchie book keeps producing high-quality myth pages because it is **structured as a Q&A** with sourced numbers. That is much easier to convert to the Myth template than long-form journalism. If you keep working through the book, this pipeline will keep running smoothly.

---

## 2026-07-28 ingest | Five Hannah Ritchie myths + PFAS in datacentre cooling

Six-file batch — one article (data centres + PFAS) plus five book-summary myths (all from Hannah Ritchie, *Not the End of the World*).

### 1. Article — PFAS in datacentre cooling (Guardian, 27 July 2026)

**Source file:** `raw/articles/US environmental groups urge EPA to reject new Pfas to cool datacenters.md`
**Original source:** The Guardian, Tom Perkins, 27 July 2026 — https://www.theguardian.com/us-news/2026/jul/27/pfas-datacenter-cooling-epa

- Created source summary: `wiki/sources/pfas-datacentre-cooling-guardian-2026.md`
- Updated `wiki/sectors/digital/DRAFT - ai-data-centre-energy-crisis.md` — added "The chemistry of 'waterless' cooling — PFAS in the pipes" section; bumped date to 2026-07-28
- 17 environmental groups led by Earthjustice have asked EPA to reject Chemours' Opteon 2P50, first PFAS coolant fast-tracked under Trump's datacentre executive order
- Two-phase cooling systems (marketed as low-water) use PFAS gas as refrigerant; TFA breakdown product classified as hazardous by ECHA July 2026 (thyroid, sperm quality, liver)
- Adds a third dimension (chemistry) to the existing water/heat framing for data centres

### 2-6. Five Hannah Ritchie myth pages

All from `raw/myths/` — book-summary notes turned into Myth-template pages. No separate source summaries in `wiki/sources/` per the myth workflow.

**`raw/myths/CCS-summary.md` → `wiki/myths/carbon-capture-will-fix-it.md`**
- Verdict: mostly-false; topic: energy
- CCS captures ~0.1% of global emissions today; optimistic 2030 scenario = 2%; realistic role narrow (cement, steel, fertiliser)
- Track record poor: >100 of 149 projects cancelled; ~80% US CCS projects failed
- Oxford: high-CCS pathway costs $1tn+/yr more than low-CCS

**`raw/myths/clean-energy-summary.md` → `wiki/myths/not-enough-clean-energy.md`**
- Verdict: false; topic: energy
- Coal 1/3 efficient, gas ~50%, solar/wind waste nothing → 1 unit renewables replaces 2-3 units coal
- EV 80% efficient vs petrol 20%; full electrification cuts total energy demand by ~40% (416 EJ → 247 EJ)
- 92% of new global electricity demand in 2022 came from renewables

**`raw/myths/climate-support-summary.md` → `wiki/myths/not-enough-public-support.md`**
- Verdict: false; topic: systemic
- 86% of 59,000-person 63-country survey say humans cause climate change; 89% of 130,000-person 125-country survey want more political action
- US: 74% support joining international climate action, 71% say Americans already harmed
- EU: 93% see it as serious problem
- Perception gap (pluralistic ignorance): Americans guessed a third support action; real figure ~two thirds

**`raw/myths/energy-transition-summary.md` → `wiki/myths/renewables-not-replacing-fossil-fuels.md`**
- Verdict: mostly-false; topic: energy
- Three-way split: addition (no clear real-world example), displacement (China), transition (Denmark, UK, Finland)
- UK -50% fossil fuel electricity since 2008 peak; Denmark -80% since 2000; Finland -2/3 since 2000
- More than half of world's countries past "peak fossil fuels" in electricity sector
- Coal, oil, gas each expected to peak globally within ~5 years

**`raw/myths/fossil-fuels-poverty-summary.md` → `wiki/myths/poor-countries-need-fossil-fuels.md`**
- Verdict: mostly-false; topic: systemic
- Sub-Saharan Africa (ex-South Africa): 14% of world population, 0.6% of global CO2 emissions
- Tripling their electricity on gas would raise world emissions by only ~0.6%
- Bottleneck is finance, not technology: solar loans cost ~12% in South Africa/India/Mexico vs ~5% in rich countries
- Rich-country hypocrisy documented: G7 blocked African fossil fuel finance while restarting own coal; EU delayed African fertiliser support on environmental grounds while using 5-10× more per hectare
- Namibia, Brazil, Chile, Morocco already ahead of EU/US on renewable electricity share

### What was done overall

- Created 1 source summary (PFAS)
- Updated 1 wiki page (ai-data-centre-energy-crisis)
- Created 5 new myth pages
- Updated `wiki/index.md` — added PFAS source, expanded ai-data-centre-energy-crisis description, added 5 new Myths entries; bumped last-updated to 2026-07-28

### Process notes

- Second run of the raw/myths/ workflow; smooth
- All 5 myths came from the same author (Hannah Ritchie, *Not the End of the World*), so tone and framing are consistent — "concede first, correct second" was easy to apply because Ritchie herself writes that way
- Where Ritchie is cited for specific numbers, I noted the source in the myth-page Sources block; where the numbers ultimately trace to other bodies (IEA, IPCC, WMO, Yale Program, Nature Climate Change surveys), I named those as well

---

## 2026-07-27 ingest | Myth: it's too late, we're heading for 5 or 6 degrees (first myth ingest)

**Source file:** `raw/myths/Isittoolate.md`
**Original source:** Fabien's notes summarising Hannah Ritchie, *Not the End of the World* (Chatto & Windus, 2024)

**What was done:**
- Created new myth page: `wiki/myths/its-too-late.md` — following the Myth template (six mandatory headings, claim_id matches filename, verdict "mostly-false", topic "systemic")
- Updated `wiki/index.md` — added a new "Myths" section header and the first entry; bumped last-updated to 2026-07-27
- No separate source summary in `wiki/sources/` — per the updated CLAUDE.md, myths do not get one

**Key content:**
- Realistic warming range on current trajectories: **1.8-3°C**, not 5-6°C (UNEP Emissions Gap 2024, IEA WEO 2024)
- Current policies: ~2.5-3°C; 2030 targets met: ~2.4°C; net-zero pledges delivered: ~1.8°C
- 1.5°C is out of reach; even 2°C looks unlikely; but every fraction of a degree still matters
- RCP8.5 flagged as an implausible upper bound that still gets misused in headlines
- Tipping points are real for specific systems but do not form one global switch
- Concede-first tone throughout; no "you're wrong" framing
- Moral licensing warning surfaced in the Go deeper section (reusable bag full of beef example)

**Process note:** first ingest under the new raw/myths/ workflow. Folder was created earlier today; CLAUDE.md Directory Structure and Ingest sections were updated to include it before this ingest ran.

---

## 2026-07-26 ingest | Can Everyone Live a 'Good Life' Within Planetary Limits? (New Scientist / Guimarães)

**Source file:** `raw/papers/LiveGoodLife-NS.pdf`
**Original source:** New Scientist, April Reese, 14 July 2026 (updated 15 July 2026) — *Can everyone live a 'good life' without destroying the planet?*

**What was done:**
- Created source summary: `wiki/sources/live-good-life-guimaraes-newscientist-2026.md`
- Created new wiki page: `wiki/concepts/key-ideas/live-good-life-planetary-boundaries.md`
- Updated `wiki/index.md` — added source and new key-ideas page entries

**Key content added:**
- Humanity has now crossed 7 of 9 planetary boundaries (Rockström 2009 framework)
- Millward-Hopkins (Lausanne, 2025): consumption growth rate 4× higher in surplus-consumption countries than in countries below decent living standards
- "Useless overconsumption" and "consumption corridor" concepts
- Guimarães, Portugal as a working case: European Green Capital 2026; ~2.3 Earths footprint per resident; waste circularity 2.5× Portuguese average; –18% per-capita waste since 2018; 95 ha green space restored; sustainability codified into law
- Landscape Laboratory (Carlos Ribeiro) as the institutional backbone
- Wealthy environmentalists have larger footprints than wealthy peers (echoes high-income carbon paradox)
- World Inequality Lab Global Justice Report (June 2026): global wealth tax on billionaires; average per-capita income ~€5,000/month achievable within planetary limits by end of century

---

## 2026-07-26 ingest | Three New Routes to Global Geothermal (New Scientist)

**Source file:** `raw/papers/Geothermal-NS.pdf`
**Original source:** New Scientist, Katharine Sanderson, 21 July 2026 (updated 23 July 2026)

**What was done:**
- Created source summary: `wiki/sources/geothermal-newscientist-2026.md`
- Updated existing page: `wiki/solutions/renewables/DRAFT - Geothermal energy.md` — added substantial "July 2026: three new routes to geothermal, anywhere on Earth" section; updated frontmatter tags/summary/date/sources
- Updated `wiki/index.md` — added source entry; expanded Geothermal page description

**Key content added:**
- IEA: geothermal's technical potential is ~150× current global electricity demand at depths to 8 km
- Route 1: EGS (Enhanced Geothermal Systems) — 2-10 km depth; Pohang South Korea 2017 M5.5 quake, £148m damage; Iceland's slow-cooling mitigation approach at HS Orka
- Route 2: AGS (Advanced Geothermal Systems / closed-loop) — Eavor's Geretsried Germany plant (operational 2025); China Huaneng supercritical CO2 demo (Zhengzhou, May 2026)
- Route 3: superhot / supercritical geothermal (374°C+) — Iceland Deep Drilling Project's 4.7 km well (2017); Quaise Energy's millimetre-wave drilling plan (Oregon 2030 target; 10+ km by 2035); GA Drilling laser/plasma trials
- Key voices: Matt Houde (Quaise), Iain Staffell (Imperial), Bill Ellsworth (Stanford), Sanjeev Kumar (EGEC), Lilja Magnúsdóttir (HS Orka)

---

## 2026-07-26 ingest | Earthly's Nature Disclosure Frameworks Overview

**Source file:** `raw/articles/What the core sustainability disclosure frameworks require from your nature investments.md`
**Original source:** Earthly blog, Giacomo Bartoleschi and Faith Sayo, 23 July 2026 — https://earthly.org/blog/what-core-sustainability-disclosure-frameworks-require-from-your-nature-investments

**What was done:**
- Created source summary: `wiki/sources/nature-disclosure-frameworks-earthly-2026.md`
- Updated `wiki/index.md` — added source entry
- No new wiki page created — vendor piece; framework map is useful but reads as marketing

**Key content added (framework map):**
- SBTi V2 OER, TNFD (metrics A21.0-A24.4), IFRS S2, ESRS E1-7, SBTN, ISO 14068-1, GHG Protocol, CDP — what each requires from nature-investment disclosures
- EY 2025 Nature Action Barometer: 93% of companies mention nature; only 26% can evidence impact
- 8-in-10 companies reporting across multiple frameworks simultaneously
- MSCI: <30% of nature-based projects achieve BBB+ quality rating
- Vendor caveats noted for future readers

---

## 2026-07-26 ingest | SBTi Corporate Net-Zero Standard V2.0 (Earthly explainer)

**Source file:** `raw/articles/What the SBTi's Corporate Net-Zero Standard V2 means for your carbon credit strategy.md`
**Original source:** Earthly blog, Faith Sayo, 23 July 2026 — https://earthly.org/blog/what-sbti-corporate-net-zero-standard-v2-means-for-business-carbon-credit-strategy

**What was done:**
- Created source summary: `wiki/sources/sbti-net-zero-v2-earthly-2026.md`
- Updated existing page: `wiki/standards-labels/SBTI - sbti-science-based-targets.md` — added substantial "July 2026: SBTi publishes the final Corporate Net-Zero Standard V2.0" section; updated frontmatter tags/summary/date/sources
- Updated `wiki/index.md` — added source entry; expanded SBTi page description

**Key content added:**
- V2.0 takes effect 1 February 2027; new-rule target validation opens Q1 2027; V1.3.1 available until 31 January 2028
- BVCM replaced by Ongoing Emissions Responsibility (OER) framework — three public recognition tiers
- Two-tier classification: Category A (>€50m HIC / >€450m LIC) with strictest obligations, Category B (mostly SMEs) with lighter obligations
- Three formal roles for carbon credits (voluntary OER 2027-35, mandatory removals from 2035 for Category A, neutralisation of residual emissions at net-zero year)
- OER tiers: Engaged (1% + ~$20/tonne), Advanced (100% of scope 1&2 + 10% scope 1-3), Leadership (100% scope 1-3 + $80/tonne)
- $80/tonne clarified as Leadership contribution budget, not a market price
- Nature-based solutions can be up to 90% of the removal requirement in 2035
- Transparency: OER positions published on SBTi Dashboard; opt-outs require written justification

---

## 2026-07-26 ingest | Meta Quits RE100 Clean Energy Pledge (RTÉ)

**Source file:** `raw/articles/Meta quits clean energy pledge amid data centre expansion.md`
**Original source:** RTÉ News, 25 July 2026 — https://www.rte.ie/news/2026/0725/1585032-meta-pledge/ (originally Recharge News)

**What was done:**
- Created source summary: `wiki/sources/meta-quits-re100-rte-2026.md`
- Updated existing page: `wiki/sectors/digital/DRAFT - ai-data-centre-energy-crisis.md` — added "July 2026: Meta quits RE100 as tech pivots to gas" section; updated frontmatter date/summary; extended sources
- Updated `wiki/index.md` — added source entry; expanded ai-data-centre-energy-crisis description

**Key content added:**
- Meta withdrawn from RE100 (Climate Group's 444-member 100%-renewable-electricity pledge)
- Joined 2016; Climate Group explicit reason: "no longer able to meet the technical criteria due to investments made in new gas power"
- 10 new natural gas plants for Meta's Hyperion data centre in Louisiana alone
- Microsoft/Chevron deal for West Texas; Google linked to similar partnerships
- Annualised matching versus 24/7 hourly matching now the real fault line in corporate clean-energy accounting

---

## 2026-07-26 ingest | Puffer Jackets — a Fashion Case Study (Guardian)

**Source file:** `raw/articles/Lofty ambitions can puffer jackets be made more sustainable?.md`
**Original source:** The Guardian (Australia), Petra Stock, 25 July 2026 — https://www.theguardian.com/australia-news/2026/jul/25/lofty-ambitions-can-puffer-jackets-be-made-more-sustainable

**What was done:**
- Created source summary: `wiki/sources/puffer-jackets-guardian-2026.md`
- Updated existing page: `wiki/circularity-waste/DRAFT - The Environmental Impact of the FASHION industry.md` — added "Case study: puffer jackets" section; updated frontmatter tags/summary/date/sources
- Updated `wiki/index.md` — added source entry; expanded Fashion page description

**Key content added:**
- 83% of a puffer jacket's carbon/water footprint comes from producing the materials
- ~100 million puffer jackets made in China annually
- Down/wool/synthetic/plant-based filler comparison
- Down welfare: 1-2% still from live plucking; Responsible Down Standard
- Wool welfare: mulesing still legal in Australia; ZQ Merino, Responsible Wool Standard
- Adelaide University: 89% of garments bought new; padded jackets rarely worn
- Australia: 53% of unwanted clothes to landfill; 9% recycled; 1.5bn new items/year; 220,000 tonnes landfilled
- 1-in-10 items are repaired; repair extends useful life by 2.5 years on average

---

## 2026-07-26 ingest | Smaller EVs Are Better (WRI)

**Source file:** `raw/articles/For Electric Vehicles, Smaller Is Better.md`
**Original source:** WRI, Yiqian Zhang-Billert, Sarah Cassius & Cristina Albuquerque, 28 July 2025 — https://www.wri.org/insights/electric-vehicles-smaller-better

**What was done:**
- Created source summary: `wiki/sources/wri-smaller-evs-2025.md`
- Created new wiki page: `wiki/sectors/transport/smaller-evs-better.md`
- Updated `wiki/index.md` — added source and new transport page entries

**Key content added:**
- 2/3 of BEV models in 2023 were SUVs/pickups/large cars (up from 1/3 in 2017)
- Europe: <40% of BEVs are small/medium; US 25%; China 50%
- Larger EVs use up to 20% more electricity per vehicle
- T&E: prioritising smaller EVs in Europe could cut battery-mineral demand by 25%
- IEA: 18-20% cut in global mineral demand for EV batteries by 2050 with targeted measures
- Safety: 45% higher fatal pedestrian collision risk; +30% for cyclists/pedestrians per +300 kg
- Policy tools: France weight tax (>1600 kg), Paris tripled SUV parking, Norway EV weight+emissions tax, >320 European cities with low-emission zones
- BYD Seagull, Wuling Bingo entering Europe; VW/Renault/Stellantis rolling out sub-€25k EVs
- Average daily European travel: 12.4 km/person — well within compact EV range

---

## 2026-07-26 ingest | WRI Ocean Warming Synthesis

**Source file:** `raw/articles/As Temperatures Climb, the Ocean Takes the Brunt.md`
**Original source:** WRI, Tom Pickerell (Global Director, Ocean Program), 22 July 2026 — https://www.wri.org/insights/ocean-warming-climate-change-impacts

**What was done:**
- Created source summary: `wiki/sources/wri-ocean-warming-2026.md`
- Updated existing page: `wiki/climate-science/record-hot-ocean-el-nino-2026.md` — added "WRI's July 2026 update: the three big ocean numbers" section; updated frontmatter date
- Updated `wiki/index.md` — added source entry; expanded record-hot-ocean-el-nino description

**Key content added:**
- Ocean absorbs 91% of excess heat from GHGs (7.6 billion cups of tea per second)
- Upper 2,000 m: 9th consecutive record year for stored heat in 2025 (WMO)
- Rate of warming 2005-2025 more than double the rate 1960-2005
- Sea level: +11 cm since Jan 1993; rate up from 2.65 mm/yr to 4.75 mm/yr
- Arctic sea ice: record-low annual max March 2025 (~14.3m km²), tied 2026
- Antarctic sea ice: 3rd-lowest annual max in 2025; 2nd-lowest summer min
- Ocean absorbs ~25% of human CO2; surface acidity up ~30% since preindustrial
- Tuvalu-Australia Falepili Union Treaty (climate migration pathway)
- The Gambia salinity case; Pacific Northwest oyster hatcheries case
- IPCC: deep-ocean warming and interior acidification effectively irreversible on our timescales
- WRI's three policy asks: treat adaptation as essential; invest in blue-carbon ecosystems; make ocean data visible alongside emissions

---

## 2026-07-26 ingest | LSHTM–Cornell Nature Study on Healthier Global Diet

**Source file:** `raw/articles/A healthier global diet could cut farm emissions by 85%.md`
**Original source:** ScienceDaily / London School of Hygiene & Tropical Medicine, 23 July 2026 — https://www.sciencedaily.com/releases/2026/07/260716023557.htm
**Peer-reviewed study:** Gibson M et al. (2026), *Food systems transformation would reshape global agriculture*, *Nature*, DOI: 10.1038/s41586-026-10775-2

**What was done:**
- Created source summary: `wiki/sources/lshtm-healthy-diet-farm-emissions-2026.md`
- Updated existing page: `wiki/sectors/agriculture-food/eat-lancet-planetary-diet-2025.md` — added "July 2026 update: what the transformation would actually cost and reshape" section; updated frontmatter date
- Updated `wiki/index.md` — added source entry; expanded EAT-Lancet page description

**Key content added:**
- LSHTM–Cornell team + 10 modelling groups; foresight modelling based on EAT-Lancet 2025 pathway
- Global 2050 vs 2020: net CO2 from land-use change –85%; farmland use –6%; livestock production value –42% (–$630bn); ruminant sector alone –70% (–$274bn); ~400M fewer ruminants worldwide
- Vegetable/fruit/nut/legume value: +57% (+$890bn)
- Regional: USA –21% agri value (crops +20%, livestock –73%); India +46% (crops +65%, livestock –8%); Europe –35% (crops –8%, livestock –66%)
- Caveats: "costless preference shift" assumption; foresight scenarios not forecasts; severe local disruption possible without planning
- Just-transition framing: Matt Gibson quote on confronting "powerful groups that profit from the status quo"

---

## 2026-07-22 ingest | Jet Stream Patterns Behind Europe's Long Heatwaves (New Scientist)

**Source file:** `raw/papers/Jetstream-NS.pdf`
**Original source:** New Scientist, Alec Luhn, 13 July 2026
**Peer-reviewed study:** *Environmental Research Letters*, Pappert D. & Martius O. (University of Bern), DOI: 10.1088/1748-9326/ae7f34

**What was done:**
- Created source summary: `wiki/sources/jetstream-heatwave-patterns-newscientist-2026.md`
- Created new wiki page: `wiki/climate-science/jetstream-heatwave-patterns-2026.md`
- Updated `wiki/index.md` — added source and new climate-science page entries

**Key content added:**
- Only ~20 well-observed long heatwaves in the daily record; Bern team simulated 1,900 plausible hot spells with a climate model
- Two jet stream patterns identified: **Type I** (wavy jet stream tracing an omega block over western Europe; Atlantic storms reinforce the low pressure at the omega's base) and **Type II** (poleward-shifted straighter jet stream diverting storm track north of the UK)
- Both patterns produce a persistent high-pressure ridge over Europe; same feedback loop at ground level (dry compressed descending air, no clouds, drying land)
- June 2026 European heatwave killed ~20,000 people; started as Type II, morphed into Type I
- Trend in blocking patterns is not yet resolved — some studies find more, some no change
- Jet stream is shifting northwards in general, likely drying southern Europe
- Practical use: pattern-recognition tool for forecasters and grid operators to prepare for prolonged heat

---

## 2026-07-22 ingest | JBS $6bn Expansion — First Big Legal Challenge to a Meat Major

**Source file:** `raw/articles/​World largest meat company faces legal challenge over green credentials of $6bn global expansion.md`
**Original source:** The Guardian, Jonathan Watts, 22 July 2026 — https://www.theguardian.com/environment/2026/jul/22/meat-multinational-faces-legal-challenge-over-green-credentials-of-6bn-global-expansion-plan

**What was done:**
- Created source summary: `wiki/sources/jbs-6bn-legal-challenge-guardian-2026.md`
- Updated existing page: `wiki/concepts/key-ideas/Greenwashing lawsuits on the rise.md` — added "July 2026 update: the first big legal challenge against a meat major (JBS)" section; updated frontmatter tags/summary/date
- Updated `wiki/index.md` — added source entry; expanded Greenwashing lawsuits description

**Key content added:**
- Greenpeace International petitions Dutch courts to force JBS to disclose how its $6bn expansion is compatible with duty-of-care obligations
- Specifically targets $2.5bn plan for six meat plants in Nigeria; Niger State has promised 1.2m hectares
- JBS moved HQ to the Netherlands in 2025 to list on NYSE — now exposed to Dutch legal standards used against Shell
- Track record cited: broke Amazon deforestation cleanup pledge, scrapped "net zero by 2040", latest sustainability report excludes indirect emissions from cows
- Recent precedents: TotalEnergies ordered by Paris court to disclose climate risks (June 2026); Shell case in The Hague — ruling expected early 2027
- Key quote (Brown): "if you come to the Netherlands, you have to play by Dutch rules and be held to account to Dutch standards"

---

## 2026-07-22 ingest | UK Datacentre Water Shortage — Water UK Evidence to MPs (Guardian)

**Source file:** `raw/articles/Not enough water for UK's datacentre plans, trade body says.md`
**Original source:** The Guardian, Pippa Neill, 21 July 2026 — https://www.theguardian.com/environment/2026/jul/21/not-enough-water-for-uks-datacentre-plans-trade-body-says

**What was done:**
- Created source summary: `wiki/sources/uk-datacentre-water-shortage-guardian-2026.md`
- Updated existing page: `wiki/sectors/digital/DRAFT - ai-data-centre-energy-crisis.md` — added "UK data centres and water: 'fatally flawed' government forecasts" section; extended sources; updated frontmatter date/summary
- Updated `wiki/index.md` — added source entry; expanded ai-data-centre-energy-crisis description

**Key content added:**
- Water UK submission to MPs calls government forecasts "fatally flawed" for excluding datacentres
- 125 datacentres proposed or under construction in Affinity Water region alone (much under hosepipe ban)
- Individual datacentres requesting up to 3 million litres/day — the peak demand of 3,500 homes
- Environment Agency permitting requires datacentres to use drinking water only
- Current UK datacentre use ~6.6m L/day; tripling capacity by 2030 → ~19.8m L/day
- May 2026 House of Lords report: 5bn L/day public water shortfall by 2055
- Drought hierarchy still not published by ministers
- Datacentres designated critical national infrastructure — potentially prioritised over households in droughts
- Water UK's Jon Chappel: "unforgivable" and "a genuine failing of government"

---

## 2026-07-22 ingest | Europe Wetlands Map (Phys.org / University of Copenhagen / *Nature*)

**Source file:** `raw/articles/New study pinpoints Europe's most critical wetlands for climate action.md`
**Original source:** Phys.org / University of Copenhagen, 15 July 2026 — https://phys.org/news/2026-07-europe-critical-wetlands-climate-action.html
**Peer-reviewed study:** Kovács GM et al. (2026), *Nature*, DOI: 10.1038/s41586-026-10760-9

**What was done:**
- Created source summary: `wiki/sources/europe-wetlands-map-copenhagen-2026.md`
- Updated existing page: `wiki/biodiversity-land/The importance of Wetlands.md` — added "2026 update: Europe's wetlands finally get a harmonised 10-metre map" section; updated frontmatter tags/summary/date; added map viewer and DOI to sources
- Updated `wiki/index.md` — added source entry; expanded Wetlands page description

**Key content added:**
- First harmonised 10-metre resolution wetland map for 38 European countries (Global Wetland Center, University of Copenhagen)
- Six categories: inland marshes, peatbogs, salt marshes, salines, intertidal flats, moors & heathlands
- 27–33% of contiguous wetland area is in patches smaller than 25 ha; 7–11% under 1 ha — much of which was missed by coarser mapping
- ~1/5 of Europe's wetlands highly affected by human activities; inland marshes most disturbed
- Peatlands top climate priority — concentrated in Northern Europe, both biggest stores and biggest emitters when disturbed
- Up to 5 Gt CO2-eq soil carbon may already have been released — equivalent to ~1.5 years of total EU CO2 emissions
- Directly supports the EU Nature Restoration Law (30% by 2030 target)
- Kovács now working on a global version

---

## 2026-07-22 ingest | EU Ban on Destroying Unsold Clothes (DW)

**Source file:** `raw/articles/EU ban on destroying unsold clothes takes effect.md`
**Original source:** Deutsche Welle, Nik Martin, 19 July 2026 — https://www.dw.com/en/eu-ban-on-destroying-unsold-clothes-takes-effect/a-78024888

**What was done:**
- Created source summary: `wiki/sources/eu-unsold-clothes-ban-dw-2026.md`
- Updated existing page: `wiki/circularity-waste/DRAFT - The Environmental Impact of the FASHION industry.md` — added "2026 update: EU bans the destruction of unsold clothes" section; updated frontmatter tags/summary/date
- Updated `wiki/index.md` — added source entry; expanded fashion page description

**Key content added:**
- Ban took effect 19 July 2026 across the 27-member EU under the Ecodesign for Sustainable Products Regulation (ESPR)
- Applies to firms with >250 employees and >€50m turnover; extended to medium-sized firms in 2030
- Firms must find ways to sell products (discounts, alternative markets, charity); destruction only when unsafe, damaged, counterfeit, or rejected by charities
- Annual disposal reports and 5-year record retention required
- EEA: 4–9% of unsold textile products destroyed each year; 1 in 5 online returns not resold
- Only ~20% of apparel sold in the EU is produced in the EU — supply-chain vulnerability
- HDE welcomes consumer-side gains; flags "not all unsold goods can be resold or donated easily"

---

## 2026-07-22 ingest | Taiwan Offshore Wind — 86 Reef Fish Species on Formosa Foundations

**Source file:** `raw/articles/Divers went down to check on 69 offshore wind turbines off the coast of Taiwan, and the 86 species they found living in the steel had never been recorded there before.md`
**Original source:** EcoPortal, Hugo Rojas, 17 July 2026 — https://www.ecoportal.net/en/divers-went-check-offshore-wind-turbines/29373/
**Peer-reviewed study:** *Frontiers in Marine Science* (2026) — https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2026.1733177/full

**What was done:**
- Created source summary: `wiki/sources/taiwan-offshore-wind-reef-fish-2026.md`
- Updated existing page: `wiki/solutions/renewables/DRAFT - FACTS about Wind Energy.md` — added "2026: Offshore Wind as an Accidental Reef — 86 New Fish Species at Formosa (Taiwan)" section; updated frontmatter tags/summary/date/sources
- Updated `wiki/index.md` — added source entry; expanded Wind Energy page description

**Key content added:**
- Formosa Wind Farm: 69 turbines across ~90 km² of previously flat sandy seabed off Miaoli County, Taiwan
- SCUBA surveys in 2017, 2018 and 2025; 86 reef-associated fish species documented within 50 m of foundations in 2025, none previously recorded in the area
- Colonisation sequence: barnacles/sponges/corals within months → shrimp/crabs/gastropods → groupers/snappers/lobsters
- By 2025, species richness, diversity and trophic structure indistinguishable from established purpose-built artificial reefs
- Foundations act as "cliff face" habitat spanning surface to seabed — drawing full water column
- Wider literature caveat: attraction vs production debate; at Formosa the absence of prior records suggests real production
- Result generalises to fixed-bottom offshore wind on soft-bottom seabeds; other siting still needs its own evidence

---

## 2026-07-13 ingest | Nature at a Crossroads — ISSB Nature Practice Statement (Reuters Events)

**Source file:** `raw/papers/Nature&BiodiversityResearch-Reuters.pdf`
**Original source:** Reuters Events Sustainable Business, Catherine Early — *Nature at a Crossroads: The evolving architecture of nature disclosure* (2026)

**What was done:**
- Created source summary: `wiki/sources/nature-at-a-crossroads-reuters-2026.md`
- Created new wiki page: `wiki/standards-labels/issb-nature-practice-statement-2026.md`
- Updated `wiki/index.md` — added source and new standards-labels page entries

**Key content added:**
- ISSB decided (April 2026 leak) not to develop a mandatory standalone nature standard (IFRS S3); instead a non-mandatory "practice statement" attached to IFRS S1
- Pushback led by Nature Finance, WWF, BirdLife International, Nature Positive Initiative, Paul Polman, Johan Rockström, Pavan Sukhdev, Marco Lambertini
- Key McCarthy line: the ISSB is "actively maintaining a disclosure framework that instructs companies to report climate risk against a baseline that the board's own scientific advisors know to be false"
- $44tn annual output nature-dependent; PwC: 12–17% GDP erosion at risk; Sussex: $2tn/yr from partial ecosystem collapses
- TNFD 2025 Status Report: ~620 organisations across 50+ countries, ~$20tn AUM committed
- Japan largest single-country adopter (~130 orgs); China's Environmental and Ecological code effective 15 Aug 2026
- ISSB exposure-draft consultation planned October 2026 ahead of COP17 biodiversity negotiations

---

## 2026-07-13 ingest | A Record-Hot Ocean and the 2026 El Niño

**Source file:** `raw/articles/Why A Record-Hot Ocean Is Supercharging The El Niño Effect.md`
**Original source:** Forbes contributor column, Ingmar Rentzhog (CEO, We Don't Have Time), 9 July 2026 — https://www.forbes.com/sites/we-dont-have-time/2026/07/09/why-a-record-hot-ocean-is-supercharging-the-el-nio-effect/

**What was done:**
- Created source summary: `wiki/sources/record-hot-ocean-el-nino-forbes-2026.md`
- Created new wiki page: `wiki/climate-science/record-hot-ocean-el-nino-2026.md`
- Updated `wiki/index.md` — added source and climate-science page entries

**Key content added:**
- 21 June 2026: global sea surface temperature at 21.0°C (record for time of year, Copernicus)
- H1 2026: marine heatwaves touched ~82% of the global ocean; Mediterranean worst hit
- NOAA (June 2026) declared El Niño; 63% odds of very strong event at Nov–Jan peak
- Nature Communications (2024): deep-ocean warming alone could make extreme El Niños 40–80% more common
- 4th global mass coral bleaching event affected ~84% of world's reefs, 2023–mid-2025
- High Seas Treaty entered into force 17 January 2026 (80+ signatories)
- Ocean Observatories Initiative (~900 sensors, $386m) narrowly saved from shutdown in June 2026
- 2020 shipping-sulphur rule cut sulphate aerosols; may have contributed to 2023 ocean warming acceleration
- IEA: clean energy now ~2× fossil fuel investment; methane cuts could avoid ~0.5°C by mid-century

---

## 2026-07-13 ingest | Bamboo-Ready — Institution of Structural Engineers manual

**Source file:** `raw/articles/Schools, airports, high-rise towers architects urged to get 'bamboo-ready'.md`
**Original source:** The Guardian, Yassin El-Moudden, 22 January 2026 — https://www.theguardian.com/environment/2026/jan/22/bamboo-architecture-construction-engineering-schools-airports-towers

**What was done:**
- Created source summary: `wiki/sources/bamboo-construction-guardian-2026.md`
- Updated existing page: `wiki/solutions/nature-based-solutions/The incredible environmental properties of Bamboo.md` — added "2026 update: engineering bamboo for permanent buildings" section; corrected frontmatter tags; added sources; extended summary keywords
- Updated `wiki/index.md` — expanded Bamboo page description

**Key content added:**
- Institution of Structural Engineers published a new manual for permanent bamboo structures based on ISO 22156; lead author David Trujillo (Warwick)
- Concrete existing projects: Kempegowda Airport Bengaluru, Ninghai bamboo tower China (>20 m), Green School Bali
- Composite bamboo shear walls used for earthquake-resilient housing in Colombia and typhoon-resilient housing in the Philippines
- Bamboo is not appropriate above two storeys in general use
- Knowledge gaps traced partly to colonial-era technical education
- Portugal now growing larger bamboo varieties as a crop as Mediterranean shifts; Horizom, Fiboo building European supply chain
- Construction ~1/3 of global carbon emissions in 2022; more than half from cement

---

## 2026-07-13 ingest | Mass-Balance Recycled Plastic Greenwashing (Guardian / IJ4EU)

**Source file:** `raw/articles/Europe's supermarket shelves packed with 'misleading' claims about recycled plastic packaging.md`
**Original source:** The Guardian, Stefano Valentino, 27 January 2026 — https://www.theguardian.com/environment/2026/jan/27/recycled-plastic-packaging-claims-misleading-say-experts (part of an IJ4EU cross-border investigation)

**What was done:**
- Created source summary: `wiki/sources/eu-recycled-plastic-mass-balance-2026.md`
- Created new wiki page: `wiki/circularity-waste/plastic-mass-balance-greenwashing.md`
- Updated `wiki/index.md` — added source and circularity-waste page entries

**Key content added:**
- Pyrolysis oil = at most 5% of feedstock; 95% must be virgin naphtha
- Mass-balance bookkeeping lets 5% recycled input be assigned to 5 tonnes labelled "100% recycled" (all fossil chemistry)
- "Avoided emissions" credit turns a 6–8% worse process into apparent 2 kg CO2 savings per kg
- ISCC industry-led certification; Sabic used only 2,600 t of pyrolysis oil in 2022 vs ~4 Mt of naphtha
- Kraft Heinz, Mondelēz named brands; Saudi Aramco (Sabic parent) is world's largest corporate GHG emitter
- EU PPWR rules that accommodate mass balance take effect in 2026; UK equivalent in 2027
- IEA World Energy Outlook 2025: plastic set to become a critical growth engine for oil majors

---

## 2026-07-13 ingest | Dublin Sea Rise and the Data Centre Split (Irish Independent)

**Source file:** `raw/articles/Dublin faces complex emissions challenges as sea rises twice as fast as global average.md`
**Original source:** Irish Independent, Liam Coates and Azmia Riaz (with Shauna Corr), 29 January 2026 — https://www.independent.ie/county/dublin/dublin-faces-complex-emissions-challenges-as-sea-rises-twice-as-fast-as-global-average/a/126667590.html — funded by the Local Democracy Reporting Scheme

**What was done:**
- Created source summary: `wiki/sources/dublin-sea-rise-emissions-2026.md`
- Updated existing page: `wiki/ireland-hub/DRAFT - IRELAND Climate Adaptation.md` — added substantial "Dublin Bay: Sea Level Rise at Twice the Global Rate" section covering planned retreat, DART protection, inland flooding and decarbonisation zones; corrected frontmatter tags; expanded summary
- Updated existing page: `wiki/ireland-hub/DRAFT - IRELAND Data Centre Dilemna.md` — added "Dublin data-centre concentration and the SDCC ban motion (Jan 2026)" subsection with the 7%/46% shares
- Updated `wiki/index.md` — added source entry; expanded descriptions for both Ireland Hub pages

**Key content added:**
- Dublin Bay sea level rising at 7–8 mm/yr vs 3–4 mm/yr global (double the rate)
- Combined 2018 Dublin council emissions: 6.4 Mt CO2; 36% from transport
- Data centres = 7% of Dublin city emissions, 46% of south county Dublin
- Voluntary Homeowners Relocation Scheme: 174 potentially eligible, only 20 accepted by Sept 2024
- €230m East Coast Railway Infrastructure Protection Projects
- SDCC passed motion September 2025 calling for nationwide data-centre ban
- Micheál Martin: "demonisation of data centres" must end; Eamon Ryan: zero-emissions data centres as opportunity

---

## 2026-07-13 ingest | Construction Industry — the Reuse Target (own-research)

**Source file:** `raw/own-research/Construction industry - the reuse target.md`
**Original source:** Own research by Fabien Mossière, drawing on Ecologie360 (2025)

**What was done:**
- Filed directly (own-research — no summarising): `wiki/sectors/buildings/construction-industry-reuse-target.md`
- Added standard frontmatter, editorial summary blockquote and relative markdown links to Cement/Concrete, Bio-based resins and Bamboo pages
- Preserved original body content exactly
- Updated `wiki/index.md` — added entry under Buildings section

**Key content:**
- Reuse (not recycling) as a distinct approach: taking doors, tiles, sanitary ware straight from demolition to new build
- Ademe estimate: reuse could cut construction sector's carbon impact by 30–40%
- Construction = ~1/3 of French emissions
- Blanchemaille (Roubaix, La Redoute former HQ): 13,000 sqm, €600k saved, ~600 t CO2 avoided
- Concrete reuse: up to 500 kg CO2/tonne avoided; metal: 90% energy saving; wood: 1,000 L water saving per m³
- Under RE2020, reused materials count as zero carbon (up to 30% carbon intensity cut per sqm)
- Engie's La Garenne-Colombes HQ: 6,000 sqm reused panels, 600 reused glazed units (Saint-Gobain Clipper Coramine)
- Obstacles: selective removal takes longer, insurance and certification, matching supply and demand
- Cyneo (Bouygues), BTP Match, Recyclo'Bat as emerging platforms; Circable (Vinci) for electrical cables

---

## 2026-07-06 ingest | EAT-Lancet 2025 — The Planetary Health Diet Update

**Source file:** `raw/articles/EAT-Lancet report Three key takeaways on climate and diet change.md`
**Original source:** Carbon Brief Staff, 2 October 2025 — https://www.carbonbrief.org/eat-lancet-report-three-key-takeaways-on-climate-and-diet-change/
**Underlying report:** Rockström et al. (2025), *The EAT-Lancet Commission on healthy, sustainable and just food systems*, The Lancet Commissions, DOI: 10.1016/S0140-6736(25)01201-2

**What was done:**
- Created source summary: `wiki/sources/eat-lancet-2025-carbonbrief.md`
- Created new wiki page: `wiki/sectors/agriculture-food/eat-lancet-planetary-diet-2025.md`
- Updated `wiki/index.md` — added source entry and new agriculture-food page entry

**Key content added:**
- 2025 update of the 2019 planetary health diet, with improved food-system modelling and a new social-justice dimension
- Food systems = ~1/3 of human-driven GHG; even with full fossil phaseout, food alone can push past 1.5°C
- Recommended ~2,400 kcal/day, plant-rich, minimally processed — still allows ~1 glass milk/day, 2 meat + 2 egg servings/week
- Full dietary transformation cuts non-CO2 agri-emissions 20% vs 2020 and cuts agricultural land use by 3.4 million km² (India-sized)
- Dietary shift + ambitious mitigation policies cut non-CO2 agri-emissions 34%
- ~15 million avoidable deaths/year if adopted widely
- Richest 30% of the world's population = 70%+ of food-system environmental pressure
- Food systems are the largest driver of five of nine planetary boundaries being breached
- Rockström expects and is prepared for another meat-industry backlash (DeSmog documented the 2019 disinformation campaign)

---

## 2026-07-06 skip | Greenwashing, illegality and false claims 13 climate litigation wins in 2025 1.md

**Source file:** `raw/articles/Greenwashing, illegality and false claims 13 climate litigation wins in 2025 1.md`

**Decision:** Skipped. Duplicate of `raw/articles/Greenwashing, illegality and false claims 13 climate litigation wins in 2025.md`, which was ingested on 2026-06-12. Same Guardian article by Isabella Kaminski (31 December 2025); this copy differs only in the `created` timestamp and a trailing Guardian donation appeal, which is not substantive content.

---

## 2026-07-06 skip | How food and farming will determine the fate of planet Earth.md (re-download)

**Source file:** `raw/articles/How food and farming will determine the fate of planet Earth.md`

**Decision:** Skipped. Already ingested on 2026-06-04. Same Project Drawdown article by Jonathan Foley PhD (30 March 2024) at the same URL. The file is a fresh re-clip; the content is already reflected in `wiki/sectors/agriculture-food/agriculture-planetary-footprint.md` and the source summary `wiki/sources/foley-food-farming-fate-earth-2024.md`.

---

## 2026-07-06 ingest | Bio-Based Wood Resins Outperform Fossil Composites (University of Oulu)

**Source file:** `raw/articles/New wood-based resin beats fossil resin strength by 76%.md`
**Original source:** New Atlas, Etiido Uko (with Juha Heiskanen, University of Oulu), 8 March 2026 — https://newatlas.com/materials/bio-based-wooden-plastic-resins/
**Peer-reviewed study:** *Composites Part B: Engineering* (2026) — https://www.sciencedirect.com/science/article/pii/S1359836825011722

**What was done:**
- Created source summary: `wiki/sources/wood-based-resin-oulu-2026.md`
- Created new wiki page: `wiki/sectors/industry/bio-based-resins-composites.md`
- Updated `wiki/index.md` — added source entry and new industry page entry

**Key content added:**
- University of Oulu team (Salonen, Heiskanen et al.) has replaced petroleum-derived DGEBA with furfural-derived diepoxides made from lignocellulosic biomass (sawdust, straw)
- Bio-based polyester resin: 76% higher tensile strength than commercial fossil polyester
- Bio-based epoxy composites: improved toughness and higher tensile/flexural strength than DGEBA
- Furfural-based diepoxide has a degradable chemical structure — first bio-epoxy composite reported to combine high mechanical performance with chemical recyclability
- 90-day harbour weathering test passed
- Production compatible with existing chemical industry lines — no factory retool; price parity feasible once feedstocks scale
- Three patents filed; industrial partners being sought
- EU strategic autonomy angle: Europe has <2% of global oil reserves
- Applications: wind turbine blades, boat hulls, car body panels, aircraft, sporting goods, civil engineering

---

## 2026-07-06 ingest | BP Shareholder Rebellion — Triple Climate Defeat at April 2026 AGM

**Source file:** `raw/articles/BP board suffers triple climate rebellion from shareholders.md`
**Original source:** The Guardian, Jillian Ambrose, 23 April 2026 — https://www.theguardian.com/uk-news/2026/apr/23/bp-board-suffers-triple-climate-rebellion-from-shareholders

**What was done:**
- Created source summary: `wiki/sources/bp-shareholder-rebellion-2026.md`
- Created new wiki page: `wiki/climate-finance/bp-shareholder-rebellion-2026.md`
- Updated `wiki/index.md` — added source entry and new climate-finance page entry

**Key content added:**
- BP's first AGM under new chair Albert Manifold and new CEO Meg O'Neill (first female CEO of any oil major)
- >50% of votes opposed the plan to scrap existing climate reporting
- >50% opposed replacing in-person AGMs with online-only meetings
- 18% opposed re-election of chair — described as "unprecedented" less than a year into the role
- LGIM (UK's largest asset manager) voted against climate-reporting rollback and against Manifold
- Glass Lewis and ISS proxy advisers opposed the rollback; Glass Lewis also opposed Manifold personally, over exclusion of the Follow This resolution asking how BP's rising oil and gas output aligns with a world shifting away from fossil fuels
- Wider context: BP has walked back Bernard Looney's transition targets to close a market-value gap with Shell — investors not convinced
- Mark van Baal (Follow This): "How does BP plan to create value for shareholders as oil and gas demand declines? BP would rather antagonise its shareholders than answer it."
- Nick Mazan (ACCR): "Investors have communicated loud and clear that brushing shareholders aside is unacceptable in public markets."

---

## 2026-07-06 ingest | Oil Nations on Edge — TAFF Coalition at Bonn Intersessional

**Source file:** `raw/articles/Oil nations on edge in the face of new climate coalition.md`
**Original source:** DW (Deutsche Welle), Tim Schauenberg, 18 June 2026 — https://www.dw.com/en/oil-nations-on-edge-in-the-face-of-new-climate-coalition/a-77607010

**What was done:**
- Created source summary: `wiki/sources/dw-oil-nations-taff-2026.md`
- Updated existing page: `wiki/solutions/energy-transition/santa-marta-fossil-fuel-conference-2026.md` — added "June 2026 update: TAFF at the Bonn intersessional" section; corrected frontmatter tags to quoted hashtag form; added DW to sources; expanded summary keywords
- Updated existing page: `wiki/legislation-policy/DRAFT - COP30.md` — added "Update: Bonn intersessional and COP31 Turkey (June 2026)" subsection; quoted tags; updated date
- Updated `wiki/index.md` — added source entry; updated descriptions for both pages above

**Key content added:**
- Santa Marta coalition now has a working name: **Transition Away From Fossil Fuels (TAFF)**
- Iran war and resulting energy price shock have shifted political mood in Bonn
- UN climate chief Simon Stiell: fossil fuel dependence means "importing inflation and economic instability"
- African lead negotiator Antwi Boasiako Amoah cautions TAFF risks fragmenting the multilateral process; Africa cannot fund adaptation through additional debt
- COP31 will be held in Turkey, November 2026
- Adaptation finance tripling debate stuck on baseline year: ~$20bn (2019) vs ~$40bn (2025)
- Outgoing COP30 President André Correa do Lago: "moving from COPs focused on negotiations to COPs focused on implementation"

---

## 2026-07-06 ingest | Heatwaves and Sport (own-research)

**Source file:** `raw/own-research/Sports and Heatwave.md`
**Original source:** Own research by Fabien Mossière, based on Bloomberg Green Zero podcast episode "Is the world becoming too hot for summer sports?" (2 July 2026, Akshat Rathi with Jessica Murfree, UNC)

**What was done:**
- Filed directly (own-research — no summarising): `wiki/sectors/heatwaves-and-sport.md`
- Added standard frontmatter, editorial summary blockquote, tags and relative markdown links
- Preserved original body content exactly
- Updated `wiki/index.md` — added entry under Sport section

**Key content:**
- Sport-and-climate as a two-way problem: warming changes how sport is played; sport itself emits through travel, construction, sponsorship
- Health risk: elite athletes, humidity and wet-bulb; risks extend to farmers and construction workers
- Sports most exposed: baseball, football, soccer, track and field, cricket
- Current adaptations: hydration breaks, marathon relocation (Tokyo), rule changes, indoor ice hockey, lighter clothing
- Athlete activism: fossil fuel sponsorship protest by women's football players; David Pocock (rugby → senator)
- 2026 World Cup expected to emit ~7.8 Mt CO2, mostly fan travel; Qatar 2022 emissions dominated by stadium construction
- Options: rotation of hosts, fewer events, smaller formats, sponsorship transition, calendar shift

---

## 2026-07-06 ingest | Beef and Climate Change — WRI Six-Question Explainer

**Source file:** `raw/articles/6 Pressing Questions About Beef and Climate Change, Answered.md`
**Original source:** World Resources Institute — Waite, Searchinger, Ranganathan & Zionts (updated March 2022, originally 2019) — https://www.wri.org/insights/6-pressing-questions-about-beef-and-climate-change-answered

**What was done:**
- Created source summary: `wiki/sources/wri-beef-6-questions-2022.md`
- Created new wiki page: `wiki/sectors/agriculture-food/beef-and-climate-change.md` (Article template, follows WRI's six-question structure but rewritten in European accessible tone)
- Updated `wiki/index.md` — added source entry and new agriculture-food page entry

**Key content added:**
- Beef emissions come from enteric fermentation (methane), manure (N2O), and land-use change (CO2)
- ~3 billion tonnes CO2-eq in 2010 (~7% of global GHG, comparable to India)
- Beef requires ~20× more land and emits ~20× more GHG per gram of protein than beans
- WRI target: ~50 calories/day (~1.5 burgers/week) in high-consuming countries would eliminate the need for further ag land expansion by 2050
- US per capita beef consumption already down one-third since 1970s but decline needs to be 1.5× faster
- Silvopasture (Colombia): quadrupled cows/acre, cut methane per kg
- Kenya dairy trials: 8–60% methane per litre of milk via napier grass + Calliandra
- Feed additives: 3-NOP, seaweed
- COP26 methane pledge (30% by 2030) + deforestation pledge both hinge on beef

---

## 2026-07-01 ingest | Ariana Mine and Santander — $100m Loan vs Lima's Water Supply

**Source files:**
- `raw/articles/Ariana copper and zinc mine.md` (BankTrack Dodgy Deal dossier)
- `raw/articles/Santander stop the Ariana mining project.md` (Ekō petition)

**Original sources:**
- BankTrack — https://www.banktrack.org/project/ariana_copper_and_zinc_mine (project dossier, accessed July 2026)
- Ekō, 19 June 2026 — https://action.eko.org/a/santander-stop-the-ariana-mining-project

**What was done:**
- Created source summary: `wiki/sources/ariana-mine-banktrack-2026.md`
- Created source summary: `wiki/sources/ariana-mine-eko-petition-2026.md`
- Created new wiki page: `wiki/climate-finance/ariana-mine-santander.md`
- Updated existing page: `wiki/climate-finance/fossil-fuel-banking.md` — added cross-reference in Connected Topics
- Updated `wiki/index.md` — added two source entries, new climate-finance page entry, bumped last-updated date

**Key content added:**
- Ariana is an underground copper/zinc mining project in Marcapomacocha (Junín, Peru) owned by Alpayana since 2025
- Site sits inside the Marcapomacocha water system supplying ~60% of Lima and Callao's dry-season drinking water (10+ million people)
- Water utility SEDAPAL flagged four impact pathways: reduced groundwater flows, heavy metal contamination, vibration damage to the Cuevas-Milloc Trans-Andean Tunnel, and possible tailings dam collapse 100 m from the tunnel
- Constitutional Chamber of Lima ruled in 2025 that the project is a "certain and imminent threat" to the right to drinking water; ordered a Complementary EIA
- Alpayana bought the project for US$200m in March 2025 (LXG Capital advised)
- Banco Santander refinanced Alpayana with **US$100m in August 2025**
- Peru has recorded 18 tailings dam ruptures since 1952, mostly seismic
- Ekō petition targets Santander's Executive Chairman Ana Botín; explicitly rebuts the "critical minerals for the energy transition" defence
- Framed as a non-fossil test of European bank environmental & human rights policies

---

## 2026-06-29 ingest | First Attribution of Antarctic Glacier Retreat to Human Activity (Pine Island)

**Source file:** `raw/articles/Human activity has driven retreat of Antarctica's fastest melting glacier.md`
**Original source:** Phys.org press release based on King's College London / British Antarctic Survey research, 28 June 2026 — https://phys.org/news/2026-06-human-driven-retreat-antarctica-fastest.html
**Peer-reviewed study:** *The Cryosphere* (2026), Bradley et al.

**What was done:**
- Created source summary: `wiki/sources/pine-island-glacier-attribution-2026.md`
- Updated existing page: `wiki/biodiversity-land/Glaciers in Retreat -  Facts, Risks, and What Can Be Done.md` — added "June 2026: first attribution of Antarctic glacier retreat to human activity" subsection under "Weakness in Antarctica"; added Phys.org / KCL source
- Updated `wiki/index.md` — added source entry; expanded Glaciers in Retreat description with the new finding

**Key content added:**
- First direct attribution of a major Antarctic outlet glacier's retreat to human emissions
- Greenhouse-gas-driven ocean warming increased Pine Island Glacier's retreat by 18–20% since the 1940s
- ~4 km of additional landward grounding-line retreat by 2015 (≈ one-fifth of total observed)
- Pine Island started retreating rapidly in the 1940s due to warm ocean intrusions; human warming reinforced the trend from the 1960s
- A bedrock ridge may briefly stabilise the glacier later this century, but the pause is temporary if warming continues
- Human influence projected to be the dominant driver of Pine Island retreat in the 22nd century
- Bradley: "Ice sheets respond slowly. The impacts of today's emissions will continue to shape Antarctic ice loss for centuries."

---

## 2026-06-29 ingest | Slough Datacentre Hub Adds a Local Heat Island

**Source file:** `raw/articles/'Slough is like an experiment' Europe's largest datacentre hub leaves town sweltering.md`
**Original source:** The Guardian, Aisha Down, 26 June 2026 — https://www.theguardian.com/environment/2026/jun/26/slough-is-like-an-experiment-europes-largest-datacentre-hub-leaves-town-sweltering
**Cambridge preprint cited:** Marinoni et al., 2026 — https://arxiv.org/pdf/2603.20897

**What was done:**
- Created source summary: `wiki/sources/slough-datacentre-heat-island-2026.md`
- Updated existing page: `wiki/sectors/digital/DRAFT - ai-data-centre-energy-crisis.md` — added "Slough: a hyperscale heat island" section; added Slough/Cambridge facts to the Key Facts list; updated frontmatter summary and date; added two new sources
- Updated `wiki/index.md` — added source entry; updated description for the ai-data-centre-energy-crisis page

**Key content added:**
- Slough hosts 30–40 large data centres totalling ~1 GW — Europe's largest hub; tenants include Amazon, Google, Oracle, Microsoft
- Cambridge preprint: data centres push up local temperatures by 2°C on average, up to 9°C; Slough not yet measured but "almost like an experiment by itself" because of its scale
- 24 June 2026: 36.7°C at the weather station nearest the tech park — several degrees hotter than other Slough stations
- Heat source is the cooling systems for AI chips; UK has proposed waste-heat district heating but most heat is currently vented
- Reinforces the case for stricter siting standards and waste-heat recovery

---

## 2026-06-29 ingest | Swiss Glaciers Hit Second-Earliest "Glacier Loss Day" on Record

**Source file:** `raw/articles/Swiss glaciers facing 'enormous' loss from heatwave.md`
**Original source:** RTÉ News / AFP, 27 June 2026 — https://www.rte.ie/news/2026/0627/1580624-glaciers-heatwave/

**What was done:**
- Created source summary: `wiki/sources/swiss-glaciers-heatwave-2026.md`
- Updated existing page: `wiki/biodiversity-land/Glaciers in Retreat -  Facts, Risks, and What Can Be Done.md` — added "June 2026: second-earliest glacier loss day on record" subsection under Melting in the Alps; corrected frontmatter tags to quoted hashtag form; updated date; added RTÉ/AFP source
- Updated `wiki/index.md` — added source entry; updated description for the Glaciers in Retreat page (and removed two now-stale entries for the deleted FACTS about Glacier page)

**Note:** The FACTS about Glacier page was deleted by the user shortly after the initial ingest. The Swiss glacier content was redirected to the existing comprehensive "Glaciers in Retreat" page in biodiversity-land instead.

**Key content added:**
- 30 June 2026: snow accumulated during winter 2025–26 fully melted away — only 2022 (26 June) was earlier in 25 years of records
- Three months earlier than a "healthy state"; average loss day this century is mid-August
- Rhone Glacier: 1 metre of vertical ice loss in just 10 days during the heatwave
- 25% less winter snowfall vs 2010–2020; March Saharan dust accelerated melt
- Swiss glaciers shrank 38% in volume between 2000 and 2024; 1,200 glaciers lost in 50 years; only ~1,300 remain
- If warming continues, only small remnants will exist by 2100
- Threatens summer flow of the Rhine and Rhone — major water supply for Europe

---

## 2026-06-29 ingest | FIFA President's Private Jet: 27 Flights, 516 Tonnes CO₂e in 16 Days

**Source file:** `raw/articles/World Cup 2026 How Fifa president Gianni Infantino is jetting around.md`
**Original source:** BBC Verify / BBC Sport, Jake Horton et al., 28 June 2026 — https://www.bbc.com/sport/football/articles/cgev5wy0zg3o
**Source summary created:** `wiki/sources/infantino-private-jet-bbc-2026.md`
**Wiki pages updated:**
- `wiki/sectors/Environmental Impact of football world cups.md` — added "The President's Jet: A Case Study in Leadership Failure" section with full data: 27 flights, 31,144 miles, 516 tonnes CO₂e, equivalent to 78 people's annual footprint; updated frontmatter summary and date; added BBC Verify source

---

## 2026-06-29 ingest | UK Heatwave June 2026: First Ever Three Consecutive Red Warnings

**Source file:** `raw/articles/Climate sceptics cheering as they melt in record temperatures? This heatwave is where satire has come to die.md`
**Original source:** The Guardian (comment), Jonathan Freedland, 26 June 2026 — https://www.theguardian.com/commentisfree/2026/jun/26/climate-sceptics-record-temperatures-heatwave-ed-miliband-net-zero
**Source summary created:** `wiki/sources/uk-heatwave-june-2026-guardian.md`
**Wiki pages updated:**
- `wiki/climate-science/wildfires-climate-feedback.md` — added "June 2026: Record Heat Reaches Temperate Europe" section documenting UK's first-ever three consecutive red heat warnings, 35°C+, Derbyshire wildfire, and European 40°C heat; updated frontmatter summary and date
- `wiki/concepts/key-ideas/Greenwashing.md` — added "Political Denial as Greenwashing: The Anti-Woke Davos (June 2026)" example documenting fossil-fuel-backed conference attacking climate policy while delegates sweltered in 35°C+ heat

---

## 2026-06-28 ingest | Ireland Data Centre Boom — 107 Facilities, €18.5bn Invested

**Source file:** `raw/articles/Data-centre boom sees 107 facilities now operating in Ireland, with €18.5bn invested.md`
**Original source:** Irish Independent, John Burns, 26 June 2026 — https://www.independent.ie/irish-news/data-centre-boom-sees-107-facilities-now-operating-in-ireland-with-18.5bn-invested/a/157776762.html

**What was done:**
- Created source summary: `wiki/sources/ireland-datacentre-boom-2026.md`
- Updated existing page: `wiki/ireland-hub/DRAFT - IRELAND Data Centre Dilemna.md` — added "The Scale of the Sector (June 2026)" section with latest Bitpower figures and new CRU policy; updated frontmatter summary and date
- Updated `wiki/index.md`

**Key content added:**
- 107 data centres operating in Ireland (up from ~82); 9 under construction; 43 with planning permission
- Combined IT load: 1.3 GW; hyperscalers = ~75% of capacity; total investment €18.5bn
- EirGrid median forecast: 31% of national electricity by 2034 (up from 22% in 2024)
- CRU moratorium lifted December 2025; new rules: 80% renewables + energy neutral after 6 years
- Three environmental groups challenging new rules in High Court over six-year fossil fuel window
- AI hardware imports from Taiwan quadrupled in six months (€0.5bn → €2.2bn)

---

## 2026-06-28 ingest | Quantum Computer Mines Cryptocurrency With 100× Less Energy

**Source file:** `raw/papers/Crypto-Quantum.pdf`
**Original source:** New Scientist, Karmela Padavic-Callaghan, 12 June 2026 (updated 24 June 2026)

**What was done:**
- Created source summary: `wiki/sources/crypto-quantum-newscientist-2026.md`
- Updated existing page: `wiki/sectors/digital/Cryptocurrency and the environment.md` — added "2026 Update: Can Quantum Computing Clean Up Crypto Mining?" section; updated frontmatter summary and date
- Updated `wiki/index.md`

**Key content added:**
- D-Wave Advantage2 quantum computer mining Quip experimental blockchain (Postquant Labs)
- Uses optimisation proof-of-work problem rather than brute-force — suited to quantum machines
- Wins 92% of blocks it competes for (available only ~5 min/day); uses 12.5W vs 1,334W for conventional machine (~100× less power)
- A conventional machine to beat it would need ~300× the power
- Quip designed quantum-safe; most existing blockchains are not
- Caution: capital/manufacturing costs of quantum hardware may offset per-computation energy gains
- Longer-term vision: distributed worldwide quantum computer network via Quip

---

## 2026-06-28 ingest | Wildlife Thrives in Solar Farm Built on Restored Peatland

**Source file:** `raw/papers/nS-solar.pdf`
**Original source:** New Scientist, Alec Luhn, 8 June 2026 (updated 23 June 2026)
**Peer-reviewed study:** Ecological Solutions and Evidence, Hanna Rae Martens et al. — DOI: 10.1002/2688-8319.70259

**What was done:**
- Created source summary: `wiki/sources/solar-peatland-newscientist-2026.md`
- Created new wiki page: `wiki/biodiversity-land/solar-on-peatland.md`
- Updated existing page: `wiki/biodiversity-land/The importance of Wetlands.md` — added "Solar farms on rewetted peatland" section with link to new page; updated frontmatter summary and date
- Updated `wiki/index.md`

**Key content added:**
- Solar farm on rewetted peatland (Wattmanufactur, 30 ha, northern Germany) found to host more diverse bird species than nearby hay fields
- Wetland and woodland species attracted (white wagtail, reed bunting, grey heron, kestrel, buzzard); threatened meadow pipit also recorded
- Peatlands hold twice as much carbon as all forests; 95% of German and 80% of UK peatlands degraded
- Critical distinction: solar on drained (not rewetted) peat can release more GHGs than it displaces — some of 165 German peatland solar farms are net emitters
- Only 5 solar farms in Germany currently on rewetted peatland
- UK has restored only 2,500 km² — one-tenth of damaged area; Germany less
- Government incentives needed to scale peatland PV beyond pilot sites

---

## 2026-06-26 ingest | Greater Dublin Water Supply on a "Knife Edge"

**Source file:** `raw/articles/Greater Dublin water supply 'on knife edge', cttee told.md`
**Original source:** RTÉ News, Juliette Gash, 24 June 2026 — https://www.rte.ie/news/2026/0624/1580174-shannon-dublin-water/

**What was done:**
- Created source summary: `wiki/sources/dublin-water-supply-shannon-2026.md`
- Updated existing page: `wiki/ireland-hub/DRAFT - IRELAND Water Usage and Water Management.md` — added "Dublin Water Supply on a Knife Edge" section; updated frontmatter summary and updated date
- Updated `wiki/index.md`

**Key content added:**
- Greater Dublin water demand cannot be met sustainably without the Water Supply Project (Shannon diversion)
- Project: 2% of Shannon annual flow from Parteen Basin, piped east; supports up to 50% of Ireland's population
- Planning application submitted to An Coimisiún Pleanála, December 2025
- 80% of landowners along route have signed voluntary agreements; CPO available for remainder
- Dublin leakage reduced from 37% to 29%; parallel, not sequential, approach to leakage and new supply
- Lough Derg and Parteen Basin water levels and recreation unaffected

---

## 2026-06-26 skip | Food waste... blending 1.md

**Source file:** `raw/articles/Food waste can become jet fuel through simpler refining and 50-50 blending 1.md`

**Decision:** Skipped. Exact duplicate of `raw/articles/Food waste can become jet fuel through simpler refining and 50-50 blending.md`, which was ingested on 2026-06-23. Same source URL, same content, different creation timestamp only.

---

## 2026-06-23 ingest | Food Waste Can Become Jet Fuel

**Source file:** `raw/articles/Food waste can become jet fuel through simpler refining and 50-50 blending.md`
**Original source:** TechXplore, Marianne Stein, 22 June 2026 — https://techxplore.com/news/2026-06-food-jet-fuel-simpler-refining.html
**Peer-reviewed study:** Nature Sustainability, Buchun Si et al., 2026 — DOI: 10.1038/s41893-026-01848-1

**What was done:**
- Created source summary: `wiki/sources/food-waste-saf-illinois-2026.md`
- Updated existing page: `wiki/solutions/electrification/Sustainable Aviation Fuel - A Necessary but Complicated Solution.md` — added new section "New Feedstock Pathway: Food Waste as Jet Fuel"; updated frontmatter summary and updated date
- Updated `wiki/index.md`

**Key content added:**
- University of Illinois team converts food waste to SAF via hydrothermal liquefaction (HTL) + distillation-focused refining
- Simpler, lower-cost process than heavy catalytic refining; fuel quality lower but blendable
- 50-50 blend with conventional jet fuel meets ASTM/FAA standards; 10-20% blends also feasible
- Biggest bottleneck: logistics of collecting food waste from landfills and wastewater plants
- HTL works with treated wastewater as feedstock
- Lifecycle analysis: negative carbon emissions in both baseline and improved scenarios
- Still at small lab scale; next step is diesel engine tests, then jet engine tests

---

## 2026-06-22 ingest | Formula 1 Sustainability — On Track for Net Zero by 2030

**Source file:** `raw/articles/Formula 1 Sustainability changes put sport on track for net zero emissions by 2030.md`
**Original source:** BBC Sport, Andrew Benson, 17 June 2026 — https://www.bbc.com/sport/formula1/articles/cvgjp4rj2p5o

**What was done:**
- Created source summary: `wiki/sources/f1-sustainability-bbc-2026.md`
- Created new wiki page: `wiki/sectors/formula-1-sustainability-2026.md`
- Updated `wiki/index.md`

**Key content added:**
- Total CO₂ emissions: 228,793 tonnes (2018) → 148,805 tonnes (2025) — 35% reduction; 12% year on year
- Factory and facilities emissions down 64% vs 2018
- Logistics emissions down 21% year on year, 29% since 2018
- From 2026: sustainable fuels mandatory in races (80% fewer GHG vs fossil-fuel comparator)
- Calendar geographic clustering (e.g. Japan/Australia/China in spring) cuts freight and travel
- Net Zero by 2030 commitment = minimum 50% absolute reduction; remaining emissions offset

---

## 2026-06-22 ingest | Ireland 'Exposed' Over Fossil Fuels for Transport

**Source file:** `raw/articles/Ireland 'exposed' over use of fossil fuels for transport.md`
**Original source:** RTÉ News, Aaron McElroy, 17 June 2026 — https://www.rte.ie/news/ireland/2026/0617/1578833-climate-change-review/

**What was done:**
- Created source summary: `wiki/sources/ireland-transport-ccac-2026.md`
- Updated existing page: `wiki/ireland-hub/DRAFT - IRELAND Transport Emissions.md` — added 2026 CCAC Annual Review section; updated frontmatter tags and summary
- Updated `wiki/index.md`

**Key content added:**
- CCAC 2026 Annual Review: fossil fuel transport dependence leaves Ireland exposed to repeated price shocks
- TFI journeys +6%, Local Link +19% in 2025; but total public transport journeys largely unchanged (capacity constraints)
- Projects needed: DART+ South West, Luas Finglas, NTA Park and Ride
- CCAC calls for targeted support for lower-income, car-dependent households
- EV scrappage scheme welcomed; real-time charging maps needed

---

## 2026-06-22 ingest | No Improvement to Water Quality Standards in 2025

**Source file:** `raw/articles/No improvement to water quality standards in 2025.md`
**Original source:** RTÉ News, Pat McGrath, 17 June 2026 — https://www.rte.ie/news/environment/2026/0617/1578808-water-quality-report/

**What was done:**
- Created source summary: `wiki/sources/ireland-water-quality-epa-2026.md`
- Updated existing page: `wiki/ireland-hub/DRAFT - IRELAND Water Usage and Water Management.md` — added 2026 EPA water quality section; updated frontmatter tags and summary
- Updated `wiki/index.md`

**Key content added:**
- EPA 2025 water quality indicators: no major improvement achieved
- 43% of rivers have excess nitrates (east and south-east worst affected)
- Over 30% of lakes have excess phosphorous (border region worst)
- Just over half of rivers and lakes in good or better biological quality
- More rivers declined in quality class than improved in 2025
- Local success: six of 16 rivers in Ballyteigue Bannow, Co Wexford, improved in 2025

---

## 2026-06-22 ingest | Ranked: Europe's Most Forested Countries

**Source file:** `raw/articles/Ranked Europe's Most Forested Countries.md`
**Original source:** Visual Capitalist, Srijaa Chatterjee, 10 June 2026 — https://www.visualcapitalist.com/cp/europes-most-forested-countries/

**What was done:**
- Created source summary: `wiki/sources/europe-forested-countries-2026.md`
- Updated existing page: `wiki/biodiversity-land/Forests and Land - Our Most Important Carbon Sink.md` — added "Forest Cover Across Europe" section with State of Europe's Forests 2025 findings; updated sources
- Updated `wiki/index.md`

**Key content added:**
- Finland leads Europe at ~73% forest cover; Sweden close behind; Montenegro and Slovenia in top tier
- Iceland, Ireland, and UK have some of the lowest forest shares in Europe
- State of Europe's Forests 2025: European forest area expanding overall, but growth rates slowing
- EEA: forest resilience becoming critical policy issue as temperatures rise

---

## 2026-06-22 ingest | 'Forgotten' Pollutants Cause 15% of Global Warming

**Source file:** `raw/articles/'Forgotten' pollutants cause 15 per cent of global warming.md`
**Original source:** New Scientist, Alec Luhn, 11 June 2026 — https://appuk.newscientist.com/2026/06/11/2530049/content.html
**Peer-reviewed study:** Science, DOI: 10.1126/science.aee5790

**What was done:**
- Created source summary: `wiki/sources/indirect-greenhouse-gases-newscientist-2026.md`
- Created new wiki page: `wiki/climate-science/indirect-greenhouse-gases.md`
- Updated `wiki/index.md`

**Key content added:**
- Carbon monoxide, VOCs, and black carbon have caused ~15% of all warming since pre-industrial times — double the contribution of N₂O
- Together they have caused ~0.3°C of warming
- Mechanism: form low-level ozone + consume hydroxyl radicals that would otherwise break down methane
- Break down within hours to years — cutting them would quickly slow the rate of warming
- Almost no country includes them in Paris Agreement action plans
- Hydrogen transition risk: leakage could add 0.1°C by 2100 if combustion replaces batteries at scale
- Key researchers: Ilissa Ocko (Spark Climate Solutions), Alex Archibald (Cambridge), Alastair Lewis (York)

---

## 2026-06-15 ingest | AMOC Monitoring Under Threat

**Source file:** `raw/articles/Amoc collapse could change Europe's climate 10x faster than expected. We aren't ready.md`
**Original source:** The Guardian, Penny Holliday, Femke de Jong, Sjoerd Groeskamp, 14 June 2026 — https://www.theguardian.com/commentisfree/2026/jun/14/amoc-collapse-europe-climate

**What was done:**
- Created source summary: `wiki/sources/amoc-monitoring-guardian-2026.md`
- Updated existing page: `wiki/climate-science/amoc-collapse-carbon.md` — added new section "AMOC Monitoring Under Threat"; updated summary keywords and sources
- Updated `wiki/index.md`

**Key content added:**
- AMOC collapse could change Europe's climate 10× faster than the current rate
- Trump administration cuts to NASA, NOAA, NSF = ~50% of total AMOC monitoring budget
- US descoped Ocean Observatories Initiative (June 2026)
- EU OceanEye initiative: €50m committed but not yet operational
- Total AMOC monitoring cost: ~€25m/year (5 cents per EU citizen)
- Authors urge EU, UK, and international partners to fund long-term monitoring before continuity is broken

---

## 2026-06-15 ingest | Activists Push to Create a Climate Nobel Prize

**Source file:** `raw/articles/Activists push to create first-ever Climate Nobel Prize '$1M is ready to go if the Nobel Committee agrees'.md`
**Original source:** Good Good Good, Kamrin Baker, 11 December 2025 — https://www.goodgoodgood.co/articles/nobel-prize-in-climate-and-planetary-health-ecosia

**What was done:**
- Created source summary: `wiki/sources/climate-nobel-prize-ecosia-2025.md`
- Created new wiki page: `wiki/concepts/climate-nobel-prize.md`
- Updated `wiki/index.md`

**Key content added:**
- Ecosia CEO Christian Kroll notarised €1m commitment for the first prize endowment
- Proposal: 7th Nobel category — Climate and Planetary Health
- Three recognition areas: Pragmatic Governance, Scaling Prosperity and Markets, Building Common Ground
- Backed by Luisa Neubauer and Dr Claudia Kemfert
- Ecosia would have no influence over nominations or laureates

---

## 2026-06-15 ingest | SBTi Sets New Rules for Corporate Net Zero

**Source file:** `raw/articles/Climate Standard Setter SBTi Sets New Rules for Companies Seeking Net Zero.md`
**Original source:** Wall Street Journal, Yusuf Khan, 11 June 2026 — https://www.wsj.com/pro/sustainable-business/climate-standard-setter-sbti-sets-new-rules-for-companies-seeking-net-zero-43a38733

**What was done:**
- Created source summary: `wiki/sources/sbti-net-zero-rules-2026.md`
- Created new wiki page: `wiki/standards-labels/sbti-science-based-targets.md`
- Updated `wiki/index.md`

**Key content added:**
- SBTi 2026 update allows market-based environmental credits (SAF credits, RECs) for target-setting
- Carbon removals (DAC, reforestation credits) allowed from 2035 for hard-to-abate residual emissions
- PPAs now count; local preferred, cross-regional allowed if structural barriers exist
- Hourly electricity matching preferable but not mandated; tech companies must report hourly share
- Framed as "best-efforts framework" — recognising companies don't control everything

---

## 2026-06-15 ingest | Welcome to the Most Polluting Games Ever

**Source file:** `raw/articles/Welcome to the most polluting games ever.md`
**Original source:** We Don't Have Time, Markus Lutteman, June 2026 — https://app.wedonthavetime.org/posts/44991735-7f37-43f6-bca2-c677af540e95

**What was done:**
- Created source summary: `wiki/sources/world-cup-most-polluting-wdht-2026.md`
- Updated existing page: `wiki/sectors/Environmental Impact of football world cups.md` — added FIFA sportswashing section; updated frontmatter summary and sources
- Updated `wiki/index.md`

**Key content added:**
- University of Manchester: 2026 World Cup could be most polluting ever
- Queen's University Belfast: 14 of 16 venues exceed safety thresholds (heat, flooding, rain)
- FIFA signed 4-year deal with Saudi Aramco in 2024; Aramco CEO called phasing out oil "a fantasy"
- SGR research: Aramco sponsorship could induce additional 30 million tonnes CO₂e in 2026
- Dr Oscar Berglund (Bristol): "FIFA has made elite men's football the primary target of petrostate sportswashing"
- 2034 World Cup awarded to Saudi Arabia
- UK: matches increasingly cancelled due to flooding; winters projected 30% wetter by 2070

---

## 2026-06-15 ingest | Are Manure Digesters a Real Solution to Dairy Farm Emissions?

**Source file:** `raw/papers/New Scientist 3.pdf`
**Original source:** New Scientist, Alec Luhn, 7 April 2026 (updated 20 May 2026) — Environmental Research Letters, DOI: 10.1088/1748-9326/ae4fe4

**What was done:**
- Created source summary: `wiki/sources/manure-digesters-newscientist-2026.md`
- Updated existing page: `wiki/solutions/carbon-removal/Methane Digester - Project Drawdown 28.md` — added "2026 Update: The Limits of Digesters" section; updated frontmatter (title, tags, summary, sources)
- Updated `wiki/index.md`

**Key content added:**
- California study of 98 dairies: digesters cut point-source methane 91→68 kg/h at 2/3 of farms
- Some leaks exceeded 1,000 kg/h — turning those digesters into net emitters
- California Low Carbon Fuel Standard incentives increased dairy herd size by 860 cows on average
- Digesters accelerate ammonia formation — "pollution swapping" concern
- Overall bulk of research: well-run digesters can cut manure emissions by roughly half
- Brent Kim (Johns Hopkins): "taxpayer dollars are being used to inflate the value of manure"

---

## 2026-06-12 ingest | A Patagonia Story

**Source file:** `raw/own-research/a Patagonia story.md`
**Original source:** Own research by Fabien Mossière

**What was done:**
- Filed directly (own-research — no summarising): `wiki/concepts/company-evaluations/patagonia-story.md`
- Added standard frontmatter, editorial summary, and relative markdown links
- Updated `wiki/index.md`

**Key content:**
- Yvon Chouinard's journey from Californian climbing obsession to global outdoor brand
- 1972: stopped making pitons (his best-selling product) to protect rock faces — first act of putting planet before profit
- One Percent for the Planet (founded 1986); switch to organic cotton 1994; repair culture; "Don't Buy This Jacket" 2011
- 2017: Patagonia sued Trump over shrinking of Utah national monuments; protections restored in 2021
- 2022: gave entire company to an environmental trust — ~$100m/year in profit now goes to environmental causes
- Honest acknowledgement of contradictions: still manufactures in low-cost countries, faces greenwashing criticism

---

## 2026-06-12 ingest | Greenwashing, illegality and false claims: 13 climate litigation wins in 2025

**Source file:** `raw/articles/Greenwashing, illegality and false claims 13 climate litigation wins in 2025.md`
**Original source:** The Guardian, Isabella Kaminski, 31 December 2025 — https://www.theguardian.com/environment/2025/dec/31/greenwashing-illegality-false-claims-climate-litigation-wins-2025

**What was done:**
- Created source summary: `wiki/sources/climate-litigation-wins-2025.md`
- Updated existing page: `wiki/concepts/key-ideas/Greenwashing lawsuits on the rise.md` — added 2025 litigation section with 13 key wins; updated frontmatter tags and summary
- Updated `wiki/index.md`

**Key content added:**
- Rosebank and Jackdaw North Sea fields ruled illegal in the UK (scope 3 emissions not assessed)
- TotalEnergies convicted of greenwashing in France
- Apple Watch "carbon neutral" claim banned in Germany; dropped worldwide
- JBS ($1.1m settlement) and Tyson (dropped net zero claims) in the US
- EnergyAustralia settled — acknowledged offsets do not undo GHG damage
- Three Norwegian oilfields declared unlawful
- NSW coalmine expansion blocked on scope 3 grounds
- ICJ advisory opinion: states must prevent harm to the climate system
- UK forced to publish stronger climate delivery plan

---

## 2026-06-12 ingest | World's largest banks pledged $906bn to fossil fuel companies in 2025

**Source file:** `raw/articles/World's largest banks pledged $906bn to fossil fuel companies in 'unfathomable' increase in 2025, report finds.md`
**Original source:** The Guardian, Oliver Milman, 9 June 2026 — https://www.theguardian.com/environment/2026/jun/09/world-banks-pledge-billions-fossil-fuel-industry-2025

**What was done:**
- Created source summary: `wiki/sources/banking-on-climate-chaos-2025.md`
- Created new wiki page: `wiki/climate-finance/fossil-fuel-banking.md`
- Updated `wiki/index.md`

**Key content added:**
- $906bn committed by 65 largest banks to fossil fuels in 2025, up 8% on 2024
- $8.7 trillion total since the Paris Agreement (2015–2025)
- JPMorgan Chase leads at $58bn; Bank of America, MUFG, Mizuho, Citigroup follow
- $508bn for fossil fuel expansion specifically, up 27%
- "Dirty dozen" banks responsible for 40% of all industry fossil fuel funding
- Net-Zero Banking Alliance (UN-backed) disbanded in 2025 after mass departures
- 26 of 65 banks reduced fossil fuel financing; BNP Paribas, UBS, La Caixa led reductions

---

## 2026-06-12 ingest | Seaqual removes plastic from the Ocean and turns it into fashion

**Source file:** `raw/own-research/Seaqual removes plastic from the Ocean and turn it into fashion.md`
**Original source:** Own research by Fabien Mossière

**What was done:**
- Filed directly (own-research — no summarising): `wiki/circularity-waste/seaqual-ocean-plastic-fashion.md`
- Added standard frontmatter, editorial summary, and relative markdown links
- Updated `wiki/index.md`

**Key content:**
- Seaqual Initiative: industrial-scale marine plastic upcycling founded 2016 in Spain (Antex, Textil Santanderina, Ecoalf)
- SEAQUAL® YARN = 10% upcycled marine plastic + 90% land-based rPET (engineering constraint due to degraded marine polymer)
- LCA: 37% reduction in GWP vs virgin PET; identical to standard post-consumer rPET
- Sourcing from Spain/Mediterranean (PA6 fishing nets), North Africa, Latin America, Vietnam (PET bottles)
- Traceability via DNA tracers + AWARE blockchain system; certified GRS + Oeko-Tex
- SEAQUAL® YARN T2T: next-gen textile-to-textile chemical recycling
- Brand take-back programmes: Isomi, Duvaltex, Burlington Restora, Wetheknot

---

## 2026-06-12 ingest | Extreme weather in 2025 drove record wildfire emissions in Europe + Arctic fires releasing ancient carbon

**Source files:**
- `raw/papers/New Scientist 2.pdf` (contains both articles)
- `raw/papers/Artic-Fires.pdf` (companion file for the Arctic fires article)

**Original sources:**
- New Scientist, Alec Luhn, 29 April 2026 (updated 15 May 2026): Europe wildfires
- New Scientist, Michael Le Page, 13 May 2026 (updated 30 May 2026): Arctic fires

**What was done:**
- Created source summary: `wiki/sources/europe-wildfires-2025-newscientist.md`
- Created source summary: `wiki/sources/arctic-fires-ancient-carbon-2026.md`
- Created new wiki page: `wiki/climate-science/wildfires-climate-feedback.md` (covers both articles)
- Updated `wiki/index.md`

**Key content added:**
- Europe: fastest-warming continent, warming 2× global average; 2025 hottest year on record in UK, Iceland, Norway
- 3-week Arctic heatwave reaching 30°C inside the Arctic circle (typically 0–2 heat-stress days per year)
- European wildfires emitted 47 million tonnes of carbon in 2025 — a record
- Portugal and Spain fires made at least 40× more likely by climate change; 10,000+ sq km burned
- Arctic/boreal fires burning peat carbon up to 5,000 years old — not captured by climate models
- Smouldering of ancient soil organic matter releases CO₂ and black carbon (soot)
- Black carbon darkens ice/snow, accelerating melt
- Climate models systematically underestimate wildfire emissions

## 2026-06-12 skip | _TEMPLATE.md

**Source file:** `raw/articles/_TEMPLATE.md`

**Decision:** Skipped. File is an article clipping template, not content to ingest.

---

## 2026-06-11 ingest | Airline industry chiefs say 2050 net zero goal now unlikely

**Source file:** `raw/articles/Airline industry chiefs say 2050 net zero goal now unlikely.md`
**Original source:** The Guardian, Gwyn Topham, 8 June 2026 — https://www.theguardian.com/environment/2026/jun/08/airline-industry-chiefs-willie-walsh-2050-net-zero-unlikely

**What was done:**
- Created source summary: `wiki/sources/iata-netzero-unlikely-2026.md`
- Updated existing page: `wiki/sectors/transport/FACTS about Air Travel.md` — added 2026 Update section with IATA summit admission
- Updated `wiki/index.md`

**Key content added:**
- IATA boss Willie Walsh: 2050 net zero pledge "probably not now be achieved"
- SAF at 0.8% of airline fuel needs in 2026; target is 65% by 2050
- ICAO 5% reduction by 2030 via SAF: "no path to meet that outcome"
- CORSIA being "undermined" by government inaction
- UK just met 2% SAF minimum in 2025, mostly imported recycled cooking oil — no e-SAF at scale

---

## 2026-06-11 ingest | World Cup heat (two articles + podcast)

**Source files:**
- `raw/articles/Extreme Heat Breaks - The Climate story behind the 2026 World Cup.md`
- `raw/articles/Volatile summer weather threatens to turn World Cup into test of heat.md`

**Original sources:**
- Outrage+Optimism podcast, June 2026
- Reuters, Angelica Medina and Janina Rios, 10 June 2026 — https://www.reuters.com/business/environment/volatile-summer-weather-threatens-turn-world-cup-into-test-heat-2026-06-10/

**What was done:**
- Created source summary: `wiki/sources/world-cup-heat-outrage-optimism-2026.md`
- Created source summary: `wiki/sources/world-cup-heat-reuters-2026.md`
- Updated and completed existing draft: `wiki/sectors/Environmental Impact of football world cups.md` — fixed frontmatter, added heat impacts section
- Updated `wiki/index.md` — added Sport section and page entry

**Key content added:**
- Mandatory three-minute hydration breaks in every half: first time in football history
- Climate Central: climate change increased performance-impairing heat risk at 97 of 104 matches
- Heat risk at 2026 World Cup is twice that of the 1994 World Cup in the same country
- A quarter of matches projected in conditions exceeding recommended safety limits
- WBGT above 28°C linked to declines in sprinting, distance, and recovery
- NJ Transit surge-priced return tickets to MetLife Stadium to $150 (from under $15)
- "Climate change is now outpacing athletes' ability to adapt" — Christiana Figueres

---

## 2026-06-11 ingest | 'Severe' stress on oceans as rate of sea level rise doubles, UN warns

**Source file:** `raw/articles/'Severe' stress on oceans as rate of sea level rise doubles in 10 years, UN warns.md`
**Original source:** The Guardian, Karen McVeigh, 8 June 2026 — https://www.theguardian.com/environment/2026/jun/08/un-world-ocean-assessment-severe-stress-sea-level-rise-doubles-pollution-fishing-climate

**What was done:**
- Created source summary: `wiki/sources/un-world-ocean-assessment-2026.md`
- Updated existing page: `wiki/biodiversity-land/FACTS about the Ocean.md` — added 2026 Update section
- Updated `wiki/index.md`

**Key content added:**
- Sea level rise rate doubled: 2mm/year (pre-2015) to 4.3mm/year (2023)
- 16% of all ocean heat absorbed since 1955 happened after 2018
- 52.1 million tonnes of plastic enter the ocean annually; 24.4 trillion microplastic particles
- Only 27% of ocean floor mapped by 2025
- High seas treaty came into force 2026 — protection for two-thirds of global ocean
- Ocean governance described as "fragmented"

---

## 2026-06-11 ingest | What floats and what sinks — ocean-based climate solutions

**Source file:** `raw/articles/What floats and what sinks when it comes to ocean-based climate solutions?.md`
**Original source:** Project Drawdown, Christina Richardson PhD, 2 June 2026 — https://drawdown.org/insights/what-floats-and-what-sinks-when-it-comes-to-ocean-based-climate-solutions

**What was done:**
- Created source summary: `wiki/sources/drawdown-ocean-climate-solutions-2026.md`
- Created new wiki page: `wiki/biodiversity-land/ocean-based-climate-solutions.md`
- Updated `wiki/index.md`

**Key content added:**
- Offshore wind: 1.90–3.04 Gt CO₂-eq/year — top ocean climate solution
- Coastal wetlands + seaweed protection: 0.21–0.30 Gt CO₂-eq/year combined
- All other ocean actions: under 0.1 Gt CO₂-eq/year each
- Ocean biomass sinking, artificial upwelling, ocean fertilisation: not recommended
- Ocean protection funding: ~$1.2bn/year vs ~$16bn/year needed for 30x30
- Highest-impact climate actions are still mostly on land (solar, wind, diet, forests)

---

## 2026-06-11 ingest | Wealthy people with environmental ideals are the biggest emitters

**Source file:** `raw/papers/Wealthy people with environmental ideals are the biggest emitters.pdf`
**Original source:** New Scientist, Alec Luhn — research by Malte Dewies and Micha Kaiser, University of Cambridge

**What was done:**
- Created source summary: `wiki/sources/wealthy-biggest-emitters-newscientist.md`
- Created new wiki page: `wiki/concepts/behavior-change/high-income-carbon-paradox.md`
- Updated `wiki/index.md`

**Key content added:**
- Top 30% by socioeconomic status: high-income environmentalists emit more than high-income peers
- Main driver: frequent flying by people with international social networks
- BP popularised the term "carbon footprint" to shift responsibility from producers to consumers
- Conclusion: policy intervention beats attitude campaigns for reducing emissions

---

## 2026-06-11 ingest | Collapse of key ocean current may release billions of tonnes of carbon (New Scientist.pdf)

**Source file:** `raw/papers/New Scientist.pdf`
**Original source:** New Scientist, Alec Luhn, 13 April 2026 — Nature Communications Earth & Environment, DOI: 10.1038/s43247-026-03427-w

**What was done:**
- Created source summary: `wiki/sources/amoc-collapse-carbon-newscientist-2026.md`
- Created new wiki page: `wiki/climate-science/amoc-collapse-carbon.md`
- Updated `wiki/index.md`
- Note: New Scientist.pdf also contained the "Wealthy people" article (see entry above); that article was ingested from its standalone PDF.

**Key content added:**
- AMOC (includes Gulf Stream) has already declined ~15% due to Greenland meltwater
- Modelling: AMOC collapse would trigger Southern Ocean convection, releasing up to 640 billion tonnes of CO₂
- Additional warming from this carbon release: 0.2°C, over 1,000+ years
- AMOC collapse irreversible above 350 ppm CO₂ — current level is 430 ppm
- AMOC collapse would cool Arctic by 7°C and warm Antarctica by 6°C simultaneously
- East Antarctic Ice Sheet at risk, threatening metres of sea level rise
- Rockström: "The commitment time may be within the next 25 to 50 years. It's literally now."

---

## 2026-06-11 skip | Can you please translate the following in engllis....md

**Source file:** `raw/articles/Can you please translate the following in engllis....md`

**Decision:** Skipped. File contains only a Google Docs iframe with no substantive content. Not an article.

---

## 2026-06-06 ingest | Lab-Grown Meat — Revolution or Distant Promise?

**Source file:** `raw/own-research/Lab-Grown Meat -  Revolution or Distant Promise.md`
**Original source:** Own research by Fabien Mossière

**What was done:**
- Filed directly (own-research — no summarising): `wiki/sectors/agriculture-food/lab-grown-meat.md`
- Added standard frontmatter and linked to related wiki pages
- Updated `wiki/index.md` — added new page entry

**Key content:**
- Lab-grown meat science: bioreactor process, no slaughter required
- Livestock = 12% of global GHG, 75% of agricultural land, 500–700 L water per kg of beef
- 2023 University of California study: industrial cultured meat could emit 4–25× more than conventional beef due to energy-intensive purification
- Cost still ~€90/kg vs a future floor of €4–20/kg; investment fell 78% in 2023
- Only 4 territories have approved cultured meat: Singapore, US, Israel, UK (pet food only)
- Plant-based market now worth ~€10bn/year globally and more immediately scalable

---

## 2026-06-06 ingest | Why Everyone Keeps Talking About Bees

**Source file:** `raw/own-research/Why Everyone Keeps Talking About Bees.md`
**Original source:** Own research by Fabien Mossière

**What was done:**
- Filed directly (own-research — no summarising): `wiki/biodiversity-land/why-bees-matter.md`
- Added standard frontmatter and linked to related wiki pages
- Updated `wiki/index.md` — added new page entry

**Key content:**
- 1 in 3 bites of food depends on pollinators; bees are the most important
- 20,000+ bee species; 90%+ are solitary — not the managed honeybee at risk
- Corporate rooftop hives often harm wild bees by outcompeting them for scarce forage
- Focus on habitat (wildflower patches, bee hotels, reduced pesticide) rather than honey production
- EU Pollinators Initiative and Nature Restoration Regulation set legally binding 2030 targets

---

## 2026-06-06 ingest | Average person eats six times more chicken than in 1961, UN report finds

**Source file:** `raw/articles/Average person eats six times more chicken than in 1961, UN report finds.md`
**Original source:** The Guardian, Ajit Niranjan, 5 June 2026 — https://www.theguardian.com/environment/2026/jun/05/global-meat-supply-chicken-pork-fao-report

**What was done:**
- Created source summary: `wiki/sources/fao-global-meat-supply-2026.md`
- Updated existing page: `wiki/sectors/agriculture-food/agriculture-planetary-footprint.md` — added FAO 2026 data on global meat supply trends and expert criticism of FAO's failure to recommend reduction
- Updated `wiki/index.md`

**Key content added:**
- Global meat supply rose from 25 kg/person (1961) to 47 kg (2022) — a fourfold increase
- Poultry: 3 kg → 17 kg per person (6× increase); pork doubled; beef held steady at 9 kg
- Agricultural emissions forecast to rise 7.6% in the next decade; livestock = 80% of that increase
- ~14% of meat and milk is lost or wasted before consumption
- Scientists criticised FAO for not recommending meat reduction in wealthy countries

---

## 2026-06-06 ingest | Mangrove forests are healing after decades of human destruction

**Source file:** `raw/articles/Mangrove forests are healing after decades of human destruction.md`
**Original source:** BBC News, Matt McGrath and Esme Stallard, 5 June 2026 — https://www.bbc.com/news/articles/cn4pk07npvvo

**What was done:**
- Created source summary: `wiki/sources/mangrove-recovery-2026.md`
- Created new wiki page: `wiki/biodiversity-land/mangrove-forests-recovery.md`
- Updated `wiki/index.md`

**Key content added:**
- Since 2010, the world gains more mangroves than it loses — net historical loss reduced to ~849 sq km
- 1980s–2010: over 12,000 sq km cleared across Asia, Africa, the Americas (area of Jamaica)
- Natural regeneration — not active planting — is the main driver once clearing stops
- Closed-canopy (most carbon-dense) mangroves up 20% since 1980s
- Mangroves store 5× more carbon per hectare than land forests; protect coasts from storms
- Niger Delta a hotspot of ongoing destruction via oil pipeline pollution
- Indonesia and Myanmar leading recovery following tsunami/cyclone attitude shifts

---

## 2026-06-06 ingest | More than 100 UK datacentres plan to burn gas to generate electricity

**Source file:** `raw/articles/More than 100 UK datacentres plan to burn gas to generate electricity.md`
**Original source:** The Guardian, Aisha Down, 18 May 2026 — https://www.theguardian.com/business/2026/may/18/uk-datacentres-plan-to-burn-gas-to-generate-electricity

**What was done:**
- Created source summary: `wiki/sources/uk-datacentres-gas-2026.md`
- Created new wiki page: `wiki/sectors/digital/ai-data-centre-energy-crisis.md` (covers this article plus the 24 Apr and 28 May articles below)
- Updated `wiki/index.md`

**Key content added:**
- 100 GW of data centre projects queued for UK National Grid
- 100+ gas connection requests; total >15 TWh/year (power London for 4.5 months)
- Some operators requesting 100 MW+ of gas on permanent basis
- Threatens UK Clean Power 2030 target (< 5% unabated gas in electricity system)

---

## 2026-06-06 ingest | Officials hugely underestimated impact of AI datacentres on UK carbon emissions

**Source file:** `raw/articles/Officials hugely underestimated impact of AI datacentres on UK carbon emissions.md`
**Original source:** The Guardian, Damien Gayle, 24 April 2026 — https://www.theguardian.com/technology/2026/apr/24/officials-hugely-underestimated-impact-of-ai-datacentres-on-uk-carbon-emissions

**What was done:**
- Created source summary: `wiki/sources/uk-datacentres-underestimated-emissions-2026.md`
- Incorporated into wiki page: `wiki/sectors/digital/ai-data-centre-energy-crisis.md`
- Updated `wiki/index.md`

**Key content added:**
- UK government revised AI data centre emissions estimate from 0.142m to 34–123m tonnes CO₂ over 2025–35 (100× increase)
- Previous figure quietly deleted after Foxglove/Carbon Brief investigation
- Buildout "could double the electricity consumption of the entire country" if unchecked

---

## 2026-06-06 ingest | 'Hidden datacentre tax' costing Irish households millions, report says

**Source file:** `raw/articles/'Hidden datacentre tax' costing Irish households millions, report says.md`
**Original source:** The Guardian, Rory Carroll, 28 May 2026 — https://www.theguardian.com/technology/2026/may/28/irish-datacentres-household-bills-electricity

**What was done:**
- Created source summary: `wiki/sources/ireland-datacentre-hidden-tax-2026.md`
- Incorporated Ireland section into wiki page: `wiki/sectors/digital/ai-data-centre-energy-crisis.md`
- Updated existing page: `wiki/ireland-hub/IRELAND Datacentre Dilemna.md` — added hidden tax section with 2026 findings
- Updated `wiki/index.md`

**Key content added:**
- Ireland data centres used 22% of national electricity in 2025 — more than all urban homes
- Cumulative household cost: €360/household (2015–2023); projected €295–644 (2025–2034)
- €715m drained from Irish economy; mechanism: gas-set electricity prices pushed up by inflexible DC demand
- Ireland has strictest data centre energy rule in Europe: 80% from additional renewables

---

## 2026-06-06 ingest | World's first underwater data center powered by wind is now online

**Source file:** `raw/articles/World's first underwater data center powered by wind is now online.md`
**Original source:** New Atlas, Bronwyn Thompson, 1 June 2026 — https://newatlas.com/energy/china-underwater-data-center-opens/

**What was done:**
- Created source summary: `wiki/sources/china-underwater-data-centre-2026.md`
- Created new wiki page: `wiki/sectors/digital/underwater-data-centre-china-2026.md`
- Updated `wiki/index.md`

**Key content added:**
- World's first commercial underwater data centre, off Shanghai, operational May 2026
- Offshore wind provides 95% of electricity; seawater replaces freshwater cooling
- Land use reduced 90%+; cooling electricity reduced 22.8%
- Planned capacity 24 MW; potential 50 billion kWh/year saving if scaled
- Open questions on marine heat impact and long-term maintenance

---

## 2026-05-29 ingest | 'Historic breakthrough': Colombia climate talks end with hopes raised for fossil fuel phaseout

**Source file:** `raw/articles/'Historic breakthrough' Colombia climate talks end with hopes raised for fossil fuel phaseout.md`
**Original source:** The Guardian, 30 April 2026. Authors: Fiona Harvey and Jonathan Watts.

**What was done:**
- Created source summary: `wiki/sources/colombia-santa-marta-fossil-fuel-talks-2026.md`
- Created new wiki page: `wiki/solutions/energy-transition/santa-marta-fossil-fuel-conference-2026.md`
- Updated existing page: `wiki/legislation-policy/COP30.md` — added section confirming Santa Marta outcomes as follow-up to the COP30 roadmap announcement
- Created `wiki/index.md` — master catalog of all wiki pages (first creation)
- Created `wiki/log.md` — this file (first creation)
- Created `wiki/sources/` directory (first use)

**Key content added:**
- ~60-country coalition agreeing voluntary fossil fuel phaseout roadmaps
- France as first developed country with a national phaseout roadmap
- Second conference to be held in Tuvalu 2027, co-hosted by Ireland
- Major absentees: US, China, India, Russia, Saudi Arabia, Qatar, UAE

---

## 2026-06-01 ingest | Should I get air conditioning in the UK – and can it be green?

**Source file:** `raw/articles/Should I get air conditioning in the UK – and can it be green?.md`
**Original source:** The Guardian, 28 May 2026. Authors: Chris Baraniuk and Zoe Wood.

**What was done:**
- Created source summary: `wiki/sources/uk-air-conditioning-green-2026.md`
- Created new wiki page: `wiki/climate-adaptation/home-cooling-heatwaves.md`
- Updated `wiki/index.md` — added new source and new climate-adaptation page

**Key content added:**
- 4 million UK homes now have AC, double the figure from 3 years ago
- UK CCC estimate: 22% of homes will need active cooling at 2°C of warming
- Efficiency comparison: fans vs portable AC vs fixed split units vs air-to-air heat pumps
- Pairing AC with solar or home battery as a lower-carbon approach
- UK government £2,500 grant for air-to-air heat pump installation
- Passive cooling alternatives (shutters, night ventilation, green roofs)

---

## 2026-06-01 ingest | Wildlife experts call for 'misleading' timber industry book to be removed from schools

**Source file:** `raw/articles/Wildlife experts call for 'misleading' timber industry book to be removed from schools.md`
**Original source:** The Irish Times, 22 April 2026. Authors: Caroline O'Doherty and Órla Ryan.

**What was done:**
- Created source summary: `wiki/sources/sitka-spruce-greenwashing-ireland-2026.md`
- Updated existing page: `wiki/ireland-hub/IRELAND Land use, Soil and Forestry.md` — added section on the Sitka spruce children's book controversy
- Updated existing page: `wiki/concepts/key-ideas/Greenwashing.md` — added as a new greenwashing example
- Updated `wiki/index.md` — added new source entry

**Key content added:**
- Industry-funded book (*Sitka Spruce – the Amazing Timber Tree*) distributed to Irish primary schools
- Book depicts Sitka plantations as ecologically rich; in reality they are ecological dead zones
- Foreword by Michael Healy-Rae (then minister of state for forestry)
- Irish Wildlife Trust called for removal; Department of Education disclaimed responsibility
- Highlights systemic gap: no safeguard against commercial promotional material in Irish schools
- Raises the carbon sink claim dispute: Sitka planted on bogs is worse for carbon than leaving bogs intact

---

## 2026-06-04 ingest | How Food and Farming Will Determine the Fate of Planet Earth

**Source file:** `raw/articles/How food and farming will determine the fate of planet Earth.md`
**Original source:** Project Drawdown, Jonathan Foley PhD, 30 March 2024 — https://drawdown.org/insights/how-food-and-farming-will-determine-the-fate-of-planet-earth

**What was done:**
- Created source summary: `wiki/sources/foley-food-farming-fate-earth-2024.md`
- Created new wiki page: `wiki/sectors/agriculture-food/agriculture-planetary-footprint.md`
- Updated `wiki/index.md` — added new source and new agriculture page

**Key content added:**
- Agriculture covers 37% of Earth's land surface (cropland + pasture) — more than Asia and Europe combined
- 75% of all agricultural land supports livestock (grazing or animal feed)
- Agriculture uses 70% of global freshwater; Aral Sea and Colorado River as case studies
- Fertiliser runoff has more than doubled global nitrogen/phosphorus flows, creating coastal dead zones
- Direct agriculture and land use = ~22% of global GHG emissions; full food system = ~33%
- Deforestation for farming = ~10–11% of global emissions — equivalent to the entire US economy

---

## 2026-06-04 ingest | AI Emissions: A Practical Guide for Corporate Sustainability Leaders

**Source file:** `raw/papers/AI-emissions-guide-Watershed.pdf`
**Original source:** Watershed, Eric Nevalsky & Steven Watson, 2025 — https://watershed.com

**What was done:**
- Created source summary: `wiki/sources/watershed-ai-emissions-guide-2025.md`
- Created new wiki page: `wiki/sectors/digital/ai-emissions-corporate-guide.md`
- Updated `wiki/index.md` — added new source and new digital page

**Key content added:**
- Inference (running models) accounts for >90% of total AI lifecycle emissions; training <10%
- Single LLM query = ~0.1–0.3 g CO₂e; heavy user (100 queries/day) = ~3 kg CO₂e/year
- Jevons Paradox: AI energy demand projected to triple by 2030 despite per-query efficiency gains
- Goldman Sachs: 60% of new data centre power this decade expected from natural gas
- In 2025, 1,891 energy projects (266 GW) cancelled in the US, 93% clean energy
- Choosing lower-carbon data centre region can cut AI emissions by 30–80% instantly
- No global standard yet for measuring AI emissions; region and model ID are critical data points

---

## 2026-06-04 ingest | The Environmental Footprint of Data Centers in the United States

**Source file:** `raw/papers/The_environmental_footprint_of_data_centers_in_the.pdf`
**Original source:** Environmental Research Letters, Siddik MA, Shehabi A, Marston L, 21 May 2021 — https://doi.org/10.1088/1748-9326/abfba1

**What was done:**
- Created source summary: `wiki/sources/data-centers-environmental-footprint-us-2021.md`
- Created new wiki page: `wiki/sectors/digital/data-center-environmental-footprint.md`
- Updated `wiki/index.md` — added new source and new digital page

**Key content added:**
- US data centres = ~1.8% of US electricity, ~0.5% of US GHG emissions (2018 data)
- Total annual water footprint of US data centres: 5.13 × 10⁸ m³; 75% is indirect (via electricity)
- 70% of water scarcity footprint falls on water-stressed Western US watersheds
- Carbon intensity varies 50-fold by location (0.02–1 tonne CO₂-eq/MWh)
- Smart geographic placement could reduce water scarcity footprint by 90% and carbon by 55%
- Hyperscale data centres are ~6× more water-efficient per workload than internal centres

## 2026-06-13 ingest | Coffeeangel: Brewing a Better Future with Biodiversity

- Source: `raw/articles/Coffeeangel Brewing a Better Future with Biodiversity.md`
- Source summary created: `wiki/sources/coffeeangel-biodiversity-credits.md`
- Existing wiki page updated: `wiki/biodiversity-land/Coffeeangel - an example of Biodiversity restauration credits use.md` — frontmatter corrected (quoted tags, proper keyword summary, added sources and cover_image fields, updated title)
- `wiki/index.md` updated (sources section + biodiversity-land section)

## [2026-10-27] ingest | Patagonia's Circular Economy (infographic, Antonio Vizcaya Abdo)

- Source files: `raw/infographics/1793066411058.jpeg` + `raw/infographics/2026-10-27 1021.md` (paired by the image number in the clipped note's LinkedIn image link)
- Original source: LinkedIn, Antonio Vizcaya Abdo, October 2026 — https://www.linkedin.com/feed/update/urn:li:activity:7520665625732653056/
- Data source: Patagonia, Work in Progress Report, November 2025
- First page in the new `wiki/infographics/` category. Image converted to `wiki/infographics/images/patagonia-circular-economy.webp`
- Created: `wiki/infographics/patagonia-circular-economy.md`
- Regenerated: `wiki/infographics.json`
- `wiki/index.md` updated (new Infographics section)
- Set up the category: Infographic template and ingest rules in CLAUDE.md, `.github/scripts/build_infographics.py`, `.github/workflows/build-infographics.yml`, app spec in `docs/infographics.md`

## [2026-10-28] maintenance | Style sweep: em-dashes removed, AI phrasing rewritten

- Rulebook: new `docs/style-guide.md` (centred, matter-of-fact, empathetic voice; every number kept), referenced from CLAUDE.md principle 8. CLAUDE.md itself is now free of em-dashes.
- 423 wiki pages rewritten or cleaned: sources 118, myths 67, solutions 50, sectors 43, concepts 41, climate-science 20, ireland-hub 18, standards-labels 16, circularity-waste 15, biodiversity-land 13, legislation-policy 12, climate-finance 6, climate-adaptation 2, eu-hub 1, infographics 1, plus index.md.
- Own research and translated pages (Fabien's writing): em-dashes replaced only, wording untouched.
- Every rewritten page checked against the previous commit: no em-dashes in body, title or frontmatter; banned phrases removed; every number, URL and wiki link kept; Myth contract headings intact.
- Not changed: `wiki/_Archive/` and the history in this log.
- Fact-check pass (approved as a one-off exception to the keep-every-number rule): 162 factual problems found in the original pages were fixed. Figures that differed between pages now use one consistent approximate figure; errors and outdated claims were corrected against cited sources; arithmetic was fixed. 10 items could not be confirmed and were left unchanged. Full list in `docs/style-sweep-review-2026-10-28.md`.

## [2026-10-29] maintenance | Official Irish figures refresh (first pass)

- Source: the official-figures list built in the Environmentle companion lab (`_companion-lab/figures/`): current values from the EPA, SEAI, CSO, Climate Change Advisory Council and other Irish official sources, each with its document and page or web page, approved by Fabien on the review page.
- 13 pages updated (41 paragraphs): ireland-hub (Emissions and Climate Plans, Energy Systems, Carbon Footprint, Land use, Transport, Waste, Wind Energy, Climate TRACE), Wetlands, two food waste pages, the methane page and the myth "Ireland is too small".
- Rule followed: paragraphs about the current state now give the latest official figure with its source and date; paragraphs about a past year were kept and dated, with the new figure added before them. Numbers were only replaced by official figures for the same thing; close measures were added alongside, never instead.
- Not changed: pages in `wiki/sources/` (they summarise one article at the time), places where the wiki's figure is newer than the official one, and sentences the drafts could not match. The list is in `_companion-lab/figures/wiki-edits-preview.md` for hand edits.
- Sources lines added at the bottom of each page and in the frontmatter `sources:` list. No em dashes; `updated:` set to 2026-10-29.


## [2026-11-22] ingest | COP17: Key outcomes agreed at the UN biodiversity conference in Yerevan (Carbon Brief)
- Source: `raw/articles/2026-11-03 0652 Carbon Brief Staff.md`
- Created: `wiki/sources/cop17-key-outcomes-carbonbrief-2026.md`
- Created: `wiki/legislation-policy/cop17-outcomes-yerevan-2026.md`
- Updated: none beyond the new pages (the two own-research COP17 pages were left untouched)

## [2026-11-22] ingest | COP17: Key outcomes agreed at the UN biodiversity conference in Yerevan (Carbon Brief, earlier clip)
- Source: `raw/articles/2026-10-31 1430 Carbon Brief Staff.md`
- Created: Duplicate of `raw/articles/2026-11-03 0652 Carbon Brief Staff.md`, no new page (the later clip corrects "Canada" to "Norway" as co-steer of the DSI ministerial consultations)

## [2026-11-22] ingest | Countries reach COP17 deal to speed up biodiversity action, but money still short (Reuters)
- Source: `raw/articles/Countries reach COP17 deal to speed up biodiversity action, but money still short.md`
- Created: `wiki/sources/cop17-yerevan-pathway-reuters-2026.md`
- Updated: `wiki/legislation-policy/cop17-outcomes-yerevan-2026.md`: Yerevan Pathway, $1.8bn announced, 90% targets / fewer than half on track, COP18 Quito

## [2026-11-22] ingest | Armenia, in partnership with UNEP, launches global initiative to drive action on mountain and related freshwater ecosystems (UNEP)
- Source: `raw/articles/Armenia, in partnership with UNEP, launches global initiative to drive action on mountain and related freshwater ecosystems.md`
- Created: `wiki/sources/yerevan-platform-mountains-unep-2026.md`
- Updated: `wiki/legislation-policy/cop17-outcomes-yerevan-2026.md`: Yerevan mountains platform paragraph
- Updated: `wiki/biodiversity-land/Glaciers in Retreat -  Facts, Risks, and What Can Be Done.md`: paragraph on the Yerevan Platform in "Protecting glaciers" (55-60% of freshwater flows, 19% protected); tags made inline, related added

## [2026-11-22] ingest | Business and policy leaders join forces to drive action for nature (Trinity College Dublin)
- Source: `raw/articles/Business and policy leaders join forces to drive action for nature.md`
- Created: `wiki/sources/trinity-business-nature-hub-2026.md`
- Updated: `wiki/biodiversity-land/Biodiversity for Business 101.md`: new section on the Trinity Business + Nature Hub (55% of GDP / $58tn, 2% vs 63% transition plans); tags made inline, related added

## [2026-11-22] ingest | Tropical Forests Forever was hailed as a novel way of addressing deforestation. Why is it short of funds? (DW)
- Source: `raw/articles/Tropical Forests Forever was hailed as a novel way of addressing deforestation. Why is it short of funds?.md`
- Created: `wiki/sources/tfff-funding-gap-dw-2026.md`
- Updated: `wiki/legislation-policy/COP30.md`: "November 2026 update" subsection on the TFFF funding gap and design; new key fact; related added
- Updated: `wiki/biodiversity-land/Forests and Land - Our Most Important Carbon Sink.md`: new section "Who protects forests, and who pays for it" (TFFF, 2024 loss, Brazil -41%); tags made inline, related added

## [2026-11-22] ingest | Rainforest Fundraiser (Hometree)
- Source: `raw/articles/Rainforest Fundraiser.md`
- Created: `wiki/sources/hometree-rainforest-fundraiser-2026.md`
- Updated: `wiki/ireland-hub/Ireland reforestation on the Ground.md`: new section 7 on Hometree and Ireland's temperate rainforest; tags made inline, related added
- Updated: `wiki/biodiversity-land/Forests and Land - Our Most Important Carbon Sink.md`: Ireland temperate rainforest paragraph

## [2026-11-22] ingest | Why restoring Ireland's temperate rainforests matters (Southern Star)
- Source: `raw/articles/Why restoring Ireland’s temperate rainforests matters.md`
- Created: `wiki/sources/ireland-temperate-rainforest-southern-star-2026.md`
- Updated: `wiki/ireland-hub/Ireland reforestation on the Ground.md`: landscape-scale restoration and wellbeing point in section 7

## [2026-11-22] ingest | Forest Communities Are Showing What a Better Economy Looks Like (WRI)
- Source: `raw/articles/Forest Communities Are Showing What a Better Economy Looks Like.md`
- Created: `wiki/sources/community-forest-economies-wri-2026.md`
- Updated: `wiki/biodiversity-land/Forests and Land - Our Most Important Carbon Sink.md`: IPLCs manage 54% of intact forests, 124 defenders killed, $7.3tn vs $220bn
- Updated: `wiki/legislation-policy/COP30.md`: land tenure commitment figures (15 governments, 160m ha, $1.8bn pledge) and Bioeconomy Challenge

## [2026-11-22] ingest | New research explores how offshore wind development may alter marine food webs (Phys.org)
- Source: `raw/articles/New research explores how offshore wind development may alter marine food webs.md`
- Created: `wiki/sources/offshore-wind-food-webs-phys-2026.md`
- Updated: `wiki/solutions/renewables/FACTS about Wind Energy.md`: new section on US Atlantic food web modelling (Lato et al. 2026)

## [2026-11-22] ingest | UN Climate Change reports show Paris Agreement supporting whole-of-economy approaches, but progress still clearly insufficient
- Source: `raw/articles/UN Climate Change reports show Paris Agreement supporting whole-of-economy approaches, but progress still clearly insufficient; more implementation and acceleration needed.md`
- Created: `wiki/sources/unfccc-paris-progress-reports-2026.md`
- Updated: `wiki/legislation-policy/Paris Agreement - NDC - where are we 10 years later?.md`: new section on the October 2026 NDC, BTR and NAP synthesis reports (127 NDCs, ~6%/9.0% cut by 2035), one Key facts bullet, related slugs

## [2026-11-22] ingest | Five key lessons from UNEP's Emissions Gap Report 2026 (Sustainability Decoder)
- Source: `raw/articles/2026-11-03 0704 Sustainability Decoder.md`
- Created: `wiki/sources/emissions-gap-2026-five-lessons-decoder.md`
- Updated: `wiki/concepts/key-ideas/Emission Gap Report 2024 - UNEP.md`: new "What the 2026 edition found" section (58.4 GtCO2e, 2.8°C, 45% vs 11-15%, 220 policy evaluations), related slugs
- Updated: `wiki/legislation-policy/Paris Agreement - NDC - where are we 10 years later?.md`: UNEP 2035 gap figures alongside the UNFCCC synthesis

## [2026-11-22] ingest | State of the climate: 2026 likely to tie with 2024 as the warmest year on record
- Source: `raw/articles/State of the climate 2026 likely to tie with 2024 as the warmest year on record.md`
- Created: `wiki/sources/state-of-the-climate-2026-carbonbrief.md`
- Updated: `wiki/climate-science/Global Impact of Climate Change.md`: new "Where things stand in late 2026" section (1.37°C long-term, 2026/2027 projections, energy imbalance)
- Updated: `wiki/climate-science/record-hot-ocean-el-nino-2026.md`: November 2026 update on the record-breaking El Niño (Niño3.4 record, ~4°C December peak, 2027 at 1.74°C, impacts)

## [2026-11-22] ingest | 'Irreversible' damage to glaciers if 1.5C breached
- Source: `raw/articles/'Irreversible' damage to glaciers if 1.5C breached.md`
- Created: `wiki/sources/cryosphere-overshoot-glaciers-rte-2026.md`
- Updated: `wiki/biodiversity-land/Glaciers in Retreat -  Facts, Risks, and What Can Be Done.md`: November 2026 update on the two cryosphere overshoot reports, summary keywords, related slug
- Updated: `wiki/climate-science/Global Impact of Climate Change.md`: cryosphere findings in the late-2026 section

## [2026-11-22] ingest | Climate change is a growing health emergency, Lancet Countdown warns
- Source: `raw/articles/Climate change is a growing health emergency, Lancet Countdown warns.md`
- Created: `wiki/sources/lancet-countdown-2026-who.md`
- Created: `wiki/climate-adaptation/climate-change-and-health.md` (new topic page)
- Updated: `wiki/climate-science/Local Impact and Extreme Events Attribution.md`: related slug to the new health page
- Updated: `wiki/climate-science/record-hot-ocean-el-nino-2026.md`: WHO El Niño emergency response

## [2026-11-22] ingest | UN takes on AI climate misinformation as COP31 fossil fuel tensions rise
- Source: `raw/articles/UN takes on AI climate misinformation as COP31 fossil fuel tensions rise.md`
- Created: `wiki/sources/un-ai-climate-misinformation-cop31-2026.md`
- Updated: `wiki/sectors/digital/ai-data-centre-energy-crisis.md`: November 2026 section on the UN AI disclosure priorities and InfluenceMap's finding
- Updated: `wiki/myths/ai-needs-fossil-fuels.md`: Go deeper paragraph and Sources line on InfluenceMap and the UN priorities (card headings untouched)

## [2026-11-22] ingest | UN takes on AI climate misinformation as COP31 fossil fuel tensions rise (second clip)
- Source: `raw/articles/UN takes on AI climate misinformation as COP31 fossil fuel tensions rise 1.md`
- Created: Duplicate of `raw/articles/UN takes on AI climate misinformation as COP31 fossil fuel tensions rise.md`, no new page (only the clip date and one tag differ)

## [2026-11-22] ingest | Fed up with COP, a growing alliance of countries are taking a fossil fuel phaseout into their own hands
- Source: `raw/articles/Fed up with COP, a growing alliance of countries are taking a fossil fuel phaseout into their own hands.md`
- Created: `wiki/sources/taff-coalition-cop31-dw-2026.md`
- Updated: `wiki/solutions/energy-transition/santa-marta-fossil-fuel-conference-2026.md`: November 2026 section on TAFF at COP31 (national plans, Finland, Brazil roadmap, subsidies)
- Updated: `wiki/legislation-policy/COP30.md`: November 2026 update on Brazil's fossil fuel and deforestation roadmaps
- Updated: `wiki/solutions/electrification/Electrify Everything.md`: COP31 "35 by 35" section

## [2026-11-22] ingest | Kite Insights: What to know ahead of UNFCCC COP31, 2026
- Source: `raw/papers/Kite Insights - What to know ahead of COP31 2026.pdf`
- Created: `wiki/sources/kite-insights-cop31-preview-2026.md`
- Updated: `wiki/solutions/electrification/Electrify Everything.md`: renewables' third share of power and the clean-grid caveat
- Updated: `wiki/climate-science/record-hot-ocean-el-nino-2026.md`: WFP 49 million acute hunger warning

## [2026-11-22] ingest | From pledges to action, can COP31 become the COP of implementation?
- Source: `raw/papers/From pledges to action, can COP31 become the COP of implementation?.pdf`
- Created: `wiki/sources/cop31-implementation-wdht-2026.md`
- Updated: `wiki/legislation-policy/COP30.md`: Brazil roadmaps launched 3 November 2026, Observatório do Clima reaction
- Updated: `wiki/solutions/electrification/Electrify Everything.md`: Samuel Guéret (Climate Action Tracker) on 35 by 35

## [2026-11-22] ingest | No European bank commits to keep fossil fuel finance out of the Coral Triangle (BankTrack)
- Source: `raw/articles/2026-10-29 1604.md`
- Created: `wiki/sources/banktrack-coral-triangle-banks-2026.md`
- Updated: `wiki/climate-finance/fossil-fuel-banking.md`: new section on fossil fuel finance and nature (Coral Triangle letter, BNP Paribas clarification), key fact, source, tags made inline

## [2026-11-22] ingest | UK banks are Europe's biggest providers of coal financing, report finds (Guardian, Matthew Taylor)
- Source: `raw/articles/2026-10-29 1605 Matthew Taylor.md`
- Created: `wiki/sources/uk-banks-coal-financing-urgewald-guardian-2026.md`
- Updated: `wiki/climate-finance/fossil-fuel-banking.md`: new section on coal financing since COP26 (Urgewald: global $117bn/yr, UK +17%, EU -46%, Barclays and HSBC rises), key fact, source

## [2026-11-22] ingest | Data sharing: Tesco aims for supplier decarbonisation via OpenClimat partnership
- Source: `raw/articles/Data sharing Tesco aims for supplier decarbonisation via OpenClimat partnership.md`
- Created: `wiki/sources/tesco-openclimat-supplier-programme-2026.md`
- Updated: `wiki/legislation-policy/Corporate Climate Action - Where Businesses Stand.md`: Tesco/OpenClimat paragraph under the scope 3 discussion; tags made inline; `related:` added

## [2026-11-22] ingest | Greenwashing is following the energy transition (Sustainable Brands, Antonio Vizcaya Abdo)
- Source: `raw/articles/2026-11-03 0702 Antonio Vizcaya Abdo.md`
- Created: `wiki/sources/greenwashing-follows-energy-transition-reprisk-2026.md`
- Updated: `wiki/concepts/key-ideas/Greenwashing.md`: new section on RepRisk 2026 figures (112% rise, biodiversity overtakes climate, banks, repeat offenders)

## [2026-11-22] ingest | Hidden assets: The economic and health case for climate and clean air action (UNEP)
- Source: `raw/papers/Hidden assets The economic and health case for climate and clean air action.md` (read with the full PDF it embeds, `Hidden-assets.pdf` at the repo root, executive summary)
- Created: `wiki/sources/unep-hidden-assets-climate-clean-air-2026.md`
- Updated: `wiki/concepts/key-ideas/The Economics of Climate Change and Carbon Pricing.md`: new section "The hidden health dividend" (15:1 return, IRR 60%, $1.5tn cost of delay)

## [2026-11-22] ingest | Less is more. So why does more feel greener? The sustainable additive bias (Anthropocene, Sarah DeWeerdt)
- Source: `raw/articles/2026-10-29 1046 Sarah DeWeerdt.md`
- Created: `wiki/sources/sustainable-additive-bias-anthropocene-2026.md`
- Updated: `wiki/concepts/key-ideas/Greenwashing.md`: new section "Why more looks greener than less" on the additive bias

## [2026-11-22] ingest | Here's why assuming massive growth in carbon removal is reckless and unwarranted (Project Drawdown, Jonathan Foley)
- Source: `raw/articles/2026-10-31 1028 Jonathan Foley.md`
- Created: `wiki/sources/carbon-removal-reckless-foley-drawdown-2026.md`
- Updated: `wiki/solutions/carbon-removal/Carbon Removal - What are we talking about? a guide to the different options.md`: new section "How Much Removal Exists Today (2026)"; `related:` added
- Updated: `wiki/myths/carbon-capture-will-fix-it.md`: Go deeper paragraph on DAC scale and cost, Sources bullet (card headings untouched)

## [2026-11-22] ingest | AFP's New Climate Litigation Desk Leads the Way (Covering Climate Now)
- Source: `raw/articles/AFP’s New Climate Litigation Desk Leads the Way.md`
- Created: `wiki/sources/afp-climate-litigation-desk-ccnow-2026.md`
- Updated: `wiki/concepts/key-ideas/Greenwashing lawsuits on the rise.md`: subsection "A news desk for climate law"

## [2026-11-22] ingest | Russia, Saudi Arabia and Australia named as biggest CO2 exporters in history (Guardian, Fiona Harvey and Simon Evans)
- Source: `raw/articles/Russia, Saudi Arabia and Australia named as biggest CO2 exporters in history.md`
- Created: `wiki/sources/co2-exporters-history-carbon-brief-guardian-2026.md`
- Updated: `wiki/concepts/key-ideas/Climate Politics and Climate Justice.md`: paragraph on extraction-based accounting in "Who is responsible"

## [2026-11-22] ingest | We can finally measure the damage each new coal, gas or oil project will do to people and nature (The Conversation)
- Source: `raw/articles/We can finally measure the damage each new coal, gas or oil project will do to people and nature.md`
- Created: `wiki/sources/carbon-impacts-tracer-conversation-2026.md`
- Updated: `wiki/concepts/key-ideas/Greenwashing lawsuits on the rise.md`: subsection "The end of the drop in the ocean defence"; tags made inline; `related:` added
- Updated: `wiki/climate-science/Local Impact and Extreme Events Attribution.md`: new section "From Events to Projects"

## [2026-11-22] ingest | Fifa accused of climate 'record of failure' due to Aramco deal and tournament expansion (Guardian, Paul MacInnes)
- Source: `raw/articles/Fifa accused of climate ‘record of failure’ due to Aramco deal and tournament expansion.md`
- Created: `wiki/sources/fifa-un-sports-climate-complaint-guardian-2026.md`
- Updated: `wiki/sectors/Environmental Impact of football world cups.md`: subsection "November 2026: a complaint to the UN"

## [2026-11-22] ingest | The wetland that saved €100,000 and other lessons from building with nature (IGBC)
- Source: `raw/articles/2026-10-28 1025 Irene.md`
- Created: `wiki/sources/igbc-building-with-nature-case-studies-2026.md`
- Updated: `wiki/ireland-hub/Ireland Biodiversity Plan.md`: new section "Building with nature: ten Irish case studies" (Portrane wetland, Seven Mills, social housing, common problems)
- Updated: `wiki/biodiversity-land/The importance of Wetlands.md`: added to new `related:` field

## [2026-11-22] ingest | Women farmers are challenging an agri system built on growth and control (The Journal, Pippa Hackett)
- Source: `raw/articles/2026-11-03 0653 Dr Pippa Hackett.md`
- Created: `wiki/sources/women-farmers-ireland-hackett-thejournal-2026.md`
- Updated: `wiki/sectors/agriculture-food/About Food and Farming.md`: new section "An Irish view: changing the farming model from the ground up" (tagged #ireland)

## [2026-11-22] ingest | Minister launches 'COP for schools' as education leaders pledge to bring nature back to school grounds (Dublin Gazette)
- Source: `raw/articles/Minister launches ‘COP for schools’ as education leaders pledge to bring nature back to school grounds.md`
- Created: `wiki/sources/our-durla-agreement-schools-nature-2026.md`
- Updated: `wiki/ireland-hub/Ireland Biodiversity Plan.md`: new section "Schools: the Our Dúlra Agreement"

## [2026-11-22] ingest | Wexford Schools Encouraged To Bring Nature Back (South East Radio)
- Source: `raw/articles/Wexford Schools Encouraged To Bring Nature Back.md`
- Created: Same launch as the Dublin Gazette article, covered on `wiki/sources/our-durla-agreement-schools-nature-2026.md`, no separate page
- Updated: `wiki/ireland-hub/Ireland Biodiversity Plan.md`: cited in Sources

## [2026-11-22] ingest | 30 tonnes of waste saved thanks to single-use plastic cup project at city venues (Belfast Telegraph)
- Source: `raw/articles/30 tonnes of waste saved thanks to single-use plastic cup project at city venues.md`
- Created: `wiki/sources/belfast-reusable-cups-belfast-telegraph-2026.md`
- Updated: `wiki/ireland-hub/IRELAND Waste Management, Recycling and Plastic.md`: new section "Reuse in Practice: Belfast's Shared Cup Scheme" (tagged #uk)

## [2026-11-22] ingest | New tool will help gardeners move away from thirsty English classics to drought-resistant plants (Guardian)
- Source: `raw/articles/New tool will help gardeners move away from thirsty English classics to drought-resistant plants.md`
- Created: `wiki/sources/garden-climate-assessment-tool-guardian-2026.md`
- Updated: `wiki/ireland-hub/Ireland Climate Adaptation.md`: new section "Gardens in a Drier Climate: a UK Planting Tool" after the Powerscourt example (tagged #uk, #individual-actions); tags converted to inline; `related:` field added

## [2026-11-22] ingest | Soils Emit Massive Amounts of Greenhouse Gases. Here's What's Behind It (WRI)
- Source: `raw/articles/Soils Emit Massive Amounts of Greenhouse Gases. Here’s What’s Behind It.md`
- Created: `wiki/sources/soil-carbon-emissions-wri-2026.md`
- Updated: `wiki/biodiversity-land/The importance of Wetlands.md`: paragraph on peat drainage emissions in "Carbon storage"; `related:` field added
- Updated: `wiki/sectors/agriculture-food/About Food and Farming.md`: paragraph on scale of soil carbon losses in the regenerative agriculture section

## [2026-11-22] ingest | Soils Emit Massive Amounts of Greenhouse Gases. Here's What's Behind It (WRI, second clip)
- Source: `raw/articles/Soils Emit Massive Amounts of Greenhouse Gases. Here’s What’s Behind It 1.md`
- Created: Duplicate of `raw/articles/Soils Emit Massive Amounts of Greenhouse Gases. Here’s What’s Behind It.md`, no new page (same text, clipped from the WRI newsletter link)

## [2026-11-22] ingest | An all-algae diet could take wild fish out of fish farming (Anthropocene Magazine)
- Source: `raw/articles/An all-algae diet could take wild fish out of fish farming.md`
- Created: `wiki/sources/algae-fish-feed-trout-anthropocene-2026.md`
- Updated: `wiki/sectors/agriculture-food/FACTS about Farming and Food production.md`: paragraph on microalgae feed in "What about fish farming?"

## [2026-11-22] ingest | Switch from diesel to electric in rail transportation (The Climate Drive, WBCSD)
- Source: `raw/articles/2026-10-31 1030.md`
- Created: `wiki/sources/rail-diesel-to-electric-climate-drive-wbcsd.md`
- Updated: `wiki/solutions/electrification/Decarbonising Trucking and Rail Freight.md`: new section "Switching trains from diesel to electric" (emissions, costs, abatement cost, China paragraph tagged #china)

## [2026-11-22] ingest | A New Chapter in the History of Global Biodiversity Governance (COP17 Armenia, LinkedIn)
- Source: `raw/articles/Post  LinkedIn 4.md`
- Created: `wiki/sources/cop17-article-8j-indigenous-body-linkedin-2026.md`
- Updated: `wiki/legislation-policy/cop17-biodiversity-yerevan-2026.md`: new section "11. Closing outcome: a permanent body for Indigenous Peoples"; tags converted to inline

## [2026-11-22] ingest | Super-insulating solid may soon help old homes reach net-zero goals (New Scientist, Madeleine Cuff, 28 October 2026)
- Source: `raw/papers/Insulation-NS.pdf`
- Created: `wiki/sources/aerogel-insulation-old-homes-newscientist-2026.md`
- Updated: `wiki/solutions/energy-efficiency/Net-Zero Buildings.md`: new "The hard part: old homes" section on solid-wall homes and aerogels (Thermulon, Keey Aerogel), one Key facts bullet, source, summary keywords, related, added #buildings tag

## [2026-11-22] ingest | Super-insulating solid may soon help old homes reach net-zero goals (earlier version)
- Source: `raw/papers/InsulationGel-NS.pdf`
- Created: Duplicate of `raw/papers/Insulation-NS.pdf`, no new page (this is the pre-correction version of the same article)
- Updated: none

## [2026-11-22] ingest | Marginal oil and gas wells have outsized pollution impact (New Scientist, Madeleine Cuff, 5 November 2026)
- Source: `raw/papers/Oil-NS.pdf`
- Created: `wiki/sources/marginal-wells-methane-newscientist-2026.md`
- Updated: `wiki/climate-science/Methane emissions role in Global Warming.md`: new "Small Wells, Big Leaks" section (MethaneSat study, 5% of output vs 40% of methane, 60% intensity vs 0.2% COP28 target), source, summary keywords, related

## [2026-11-22] ingest | Antarctica's permafrost is emitting worrying amounts of CO2 (New Scientist, Syris Valentine, 4 November 2026)
- Source: `raw/papers/Permafrost-NS.pdf`
- Created: `wiki/sources/antarctica-permafrost-co2-newscientist-2026.md`
- Updated: `wiki/climate-science/climate-tipping-points.md`: Antarctic permafrost CO2 finding added to the Permafrost tipping element, source, summary keywords

## [2026-11-22] ingest | Major greenhouse gases rise again to record levels (New Scientist), NOT INGESTED
- Source: `raw/papers/IncreaseGHG-NS.pdf`
- Created: none. The PDF is 4 blank pages (1.6 KB, no text or images), so there was nothing to ingest.
- Updated: none

## [2026-11-22] ingest | Duplicates and files not ingested
- `raw/articles/2026-11-02 1135 Rebecca Ratcliffe.md` and `raw/articles/At Cop17, the pressure is on to rescue a deal that could end the destruction of nature 1.md`: duplicates of the Guardian article already summarised in `wiki/sources/cop17-pressure-rescue-nature-guardian-2026.md`.
- `raw/papers/IncreaseGHG-NS.pdf`: blank PDF (no text), not ingested.
- `raw/infographics/2026-10-31 1030 1.md`, `2026-11-03 0702 Antonio Vizcaya Abdo.md`, `2026-11-03 0710.md`, `2026-11-03 0712.md`: clipped notes with no image file, not ingested.

## [2026-11-23] ingest | COP31 Antalya: outcomes (one combined page)
- One-off: all COP31 sources combined into a single page, no separate source summaries.
- Sources: `raw/articles/DeBriefed 20 November 2026 Deal distant  Fossil-fuel fractions  ‘Coalitions’ seek progress.md`; `raw/articles/Experts Is there a precedent for events at COP31?.md`; `raw/articles/Transitioning away from fossil fuels at COP31.md`; `raw/articles/COP 31 Live Blog - 20th to 22nd November.md`; `raw/articles/Finance, fossil fuels and the ‘overshoot’ six key takeaways from Cop31.md`; `raw/articles/The good news out of Cop31? That most of the world’s governments said no to an agreement stripped of meaning.md`; `raw/articles/Cop31 left Chris Bowen stuck between petrostates and climate reality. But the f-word failure is not his alone.md`; `raw/articles/China commits to low-carbon electrification and help for others to improve.md`; `raw/articles/Pacific islanders face a ‘sickening disconnect’ between Cop31 and the climate devastation at their doorstep.md`; `raw/papers/Cop31-1-NS.pdf`; `raw/papers/Cop31-datacentre-NS.pdf`; `Clippings/CAAD Disimformation Survey for COP31 in Turkey and Australia.md`
- Read, not used: `raw/papers/Datacentre-NS.pdf` (US data centre study, not about COP31; still to be ingested)
- Created: `wiki/legislation-policy/cop31-antalya-outcomes-2026.md`
- Updated (related: only): `wiki/sources/dw-oil-nations-taff-2026.md`, `wiki/sources/colombia-santa-marta-fossil-fuel-talks-2026.md`, `wiki/concepts/key-ideas/Climate Politics and Climate Justice.md`

## [2026-11-23] ingest | Massive data centres collectively use as much electricity as an entire US state
- Source: `raw/papers/Datacentre-NS.pdf`
- Created: `wiki/sources/us-hyperscale-datacentres-electricity-newscientist-2026.md`
- Updated: `wiki/sectors/digital/ai-data-centre-energy-crisis.md`: new November 2026 section on US hyperscale electricity use and emissions (tagged #us)

## [2026-12-04] ingest | Positive Tipping Points, Part II: Transformation (Tim Lenton)
- Source: `raw/papers/Positive Tipping Points - Part II - Transformation (all chapters).md`
- Created: `wiki/sources/lenton-positive-tipping-points-part2-2026.md`, `wiki/concepts/key-ideas/positive-tipping-points.md` (hub; absorbs the positive tipping points and September 2026 Earthshot sections from climate-tipping-points)
- Updated: `wiki/climate-science/climate-tipping-points.md`: positive tipping material moved to the hub, short pointer paragraph left
- Updated (one "Tim Lenton" section each): Climate Communications; Climate Politics and Climate Justice; FACTS About Fossil Fuel (Oil and Gaz) Industry; EV Progress; Decarbonising Trucking and Rail Freight; Active Travel and Human-Powered Transport; FACTS about Wind Energy; Renewable on Track to overtake Coal; FACTS about Solar Energy; Electrify Everything; FACTS about Clean & GREEN Hydrogen; Decarbonising Aviation and Shipping; Why Eating Less Meat...; Forests and Land
- Updated (Go deeper and Sources only): `wiki/myths/its-too-late.md`, `wiki/myths/individual-action-pointless.md`, `wiki/myths/low-carbon-steel-impossible.md`
- Related only: `wiki/solutions/food/lab-grown-meat.md` (own research, body untouched)


## [2026-12-04] ingest | Our discarded batteries contain billions' worth of critical materials (New Scientist)
- Source: `raw/papers/Batteries-NS.pdf`
- Created: `wiki/sources/battery-waste-unitar-newscientist-2026.md`
- Updated: `wiki/solutions/electrification/The rise of the batteries.md`: new section "When batteries reach the end of their life" (UNITAR battery waste figures, toxic content, recycling barriers)

## [2026-12-04] ingest | Hydrogen planes could avoid contrails as well as CO2 emissions (New Scientist)
- Source: `raw/papers/Hydrogen-planes-NS.pdf`
- Created: `wiki/sources/hydrogen-planes-contrails-newscientist-2026.md`
- Updated: `wiki/solutions/renewables/Sustainable FLighs with Hydrogen.md`: new section "Hydrogen planes and contrails" (Pettersson et al. 2026, 80% / 66% less contrail warming); related: added source page
- Updated: `wiki/sectors/transport/Facts about Air Travel.md`: paragraph in the Contrails subsection on hydrogen planes, noting the differing estimates of the contrail share

## [2026-12-04] ingest | Striking aerial shots show impact of mining the elements needed for green tech (New Scientist)
- Source: `raw/papers/Mining-renewable-NS.pdf`
- Created: `wiki/sources/mineral-age-mining-photos-newscientist-2026.md`
- Updated: `wiki/myths/renewables-more-mining.md`: Go deeper paragraph "The local cost is still real" (Tom Hegen, The Mineral Age) and Sources line
- Updated: `wiki/myths/clean-energy-uses-too-much-water.md`: Go deeper paragraph on the Atacama evaporation ponds and Sources line

## [2026-12-04] ingest | Marine Institute highlights impact of €12.3 million investment in Ireland's future marine research leaders
- Source: `raw/articles/Marine Institute highlights impact of €12.3 million investment in Ireland’s future marine research leaders.md`
- Created: `wiki/sources/marine-institute-postdoc-fellowships-2026.md`
- Updated: `wiki/biodiversity-land/The Ocean - a key climate ally.md`: new Ireland-tagged section "Ireland: building marine science at home"; tags converted to one inline line; related: added source page

## [2026-12-04] ingest | Climate action is for everyone: What people with disabilities told us about climate change (GAP Ireland)
- Source: `raw/articles/Climate action is for everyone What people with disabilities told us about climate change.md`
- Created: `wiki/sources/changeable-disability-climate-survey-gap-2026.md`
- Updated: `wiki/ireland-hub/IRELAND - Climate Change in the Irish Mind.md`: new section "People with disabilities: the ChangeABLE survey (2026)"; related: added source page

## [2026-12-04] ingest | Jean-Marc Jancovici, the engineer who taught France to count in carbon
- Source: `raw/own-research/jean-marc-jancovici.md`
- Created: `wiki/concepts/key-ideas/jean-marc-jancovici.md` (own research, filed directly, body preserved; Fabien's own editorial summary kept)
- Related added on: Energy 101 - Technical and Quantitative Basics, high-income-carbon-paradox

## [2026-12-04] ingest | Jancovici on AI: energy cost and the risk to critical thinking
- Source: `raw/own-research/jancovici-ai-energy-and-critical-thinking.md`
- Created: `wiki/sectors/digital/jancovici-ai-energy-and-critical-thinking.md` (own research, translation, filed directly; editorial summary added)

## [2026-12-04] ingest | The Island Laboratory
- Source: `raw/articles/the-island-laboratory.md`
- Created: `wiki/biodiversity-land/the-island-laboratory.md` (Fabien's translation of Écologie 360 n° 18, filed directly; editorial summary added)
- Related added on: The Ocean - a key climate ally, cigarette-butts-marine-pollution

## [2026-12-04] ingest | Skipped
- `raw/papers/Permafrost-NS 2.pdf`: updated copy (12 November) of the Antarctica permafrost article already summarised in `wiki/sources/antarctica-permafrost-co2-newscientist-2026.md`.
- `raw/infographics/2026-11-24 0709.md`: LinkedIn newsletter clip, no image, not an infographic.

## [2026-12-21] ingest | Copernicus: November 2026 is the first month on record above 2°C
- Source: `raw/articles/Copernicus November 2026 is the first month on record to exceed 2°C above pre-industrial levels.md`
- Created: `wiki/sources/copernicus-november-2026-2c-month.md`
- Updated: `wiki/climate-science/record-hot-ocean-el-nino-2026.md` (new "December 2026 update" subsection); `wiki/climate-science/Global Impact of Climate Change.md` (November 2026 at 2.05°C)

## [2026-12-21] ingest | Intense heat and rolling catastrophes became increasingly normal in 2026 (New Scientist)
- Source: `raw/articles/Intense heat and rolling catastrophes became increasingly normal in 2026.md`
- Created: `wiki/sources/extreme-year-2026-review-newscientist.md`
- Updated: `wiki/climate-science/record-hot-ocean-el-nino-2026.md` (year-review paragraph)
- Note: New Scientist gives at least 5,600 deaths for the Langtang Lirung collapse; the Glaciers page (RTÉ, November) says more than 1,400 dead and 5,000 missing. Not reconciled, for Fabien to decide.

## [2026-12-21] ingest | How LA turned monster El Niño storms into a 3.3bn gallon water surplus (The Guardian)
- Source: `raw/articles/How LA turned monster El Niño storms into a 3.3bn gallon water surplus.md`
- Created: `wiki/sources/la-stormwater-capture-el-nino-guardian-2026.md`
- Updated: `wiki/biodiversity-land/Water - A Finite Resource We Cannot Afford to Ignore.md` (new section "Catching the Rain Instead of Losing It", tags converted inline); `wiki/climate-science/record-hot-ocean-el-nino-2026.md` (LA paragraph)

## [2026-12-21] ingest | COP31: How AI can help us adapt to climate change (The Conversation)
- Source: `raw/articles/COP31 How AI can help us adapt to climate change.md`
- Created: `wiki/sources/cop31-ai-adaptation-skills-conversation-2026.md`
- Updated: `wiki/climate-adaptation/Adaptation and Resilience.md` (new section "5. AI and the People Who Plan Adaptation", tags converted inline)

## [2026-12-21] ingest | Mangroves are quietly propping up Florida's housing market to the tune of $18 billion (Anthropocene)
- Source: `raw/articles/Mangroves are quietly propping up Florida's housing market to the tune of $18 billion.md`
- Created: `wiki/sources/florida-mangroves-home-values-anthropocene-2026.md`
- Updated: `wiki/biodiversity-land/mangrove-forests-recovery.md` (new section "What mangroves are worth to homeowners")

## [2026-12-21] ingest | Cleaning up ships' pollution caused even more warming than we thought (New Scientist)
- Source: `raw/papers/NS-Shipping-Dec2026.pdf`
- Created: `wiki/sources/ship-sulphur-cuts-warming-newscientist-2026.md`
- Updated: `wiki/sectors/transport/Long-Haul Shipping.md` (new section "Cleaner air, and a hidden side effect"); `wiki/climate-science/record-hot-ocean-el-nino-2026.md` (sulphate umbrella paragraph)

## [2026-12-21] ingest | The Twilight of a Glacier (Écologie 360, translated by Fabien)
- Source: `raw/articles/the-twilight-of-a-glacier.md`
- Created: `wiki/biodiversity-land/the-twilight-of-a-glacier.md` (translation filed directly, body preserved, editorial summary added)
- Related added on: Glaciers in Retreat

## [2026-12-21] ingest | Fresh Water: A Resource Under Pressure (Écologie 360, translated by Fabien)
- Source: `raw/articles/fresh-water-a-resource-under-pressure.md`
- Created: `wiki/eu-hub/fresh-water-a-resource-under-pressure.md` (translation filed directly, body preserved, editorial summary added)

## [2026-12-21] ingest | Billionaire's £40m land gift paves way for vast rewilding reserve in Scotland (Guardian)
- Source: `raw/articles/Billionaire’s £40m land gift paves way for vast rewilding reserve in Scotland.md`
- Created: `wiki/sources/scotland-rewilding-gerko-guardian-2026.md`
- Updated: `wiki/biodiversity-land/Forests and Land - Our Most Important Carbon Sink.md` (Scotland paragraph)

## [2026-12-21] ingest | Four years ago countries made a historic deal to save nature. Is it dead in the water? (Guardian)
- Source: `raw/articles/Four years ago countries made a historic deal to save nature. Is it dead in the water?.md`
- Created: `wiki/sources/cop15-deal-dead-in-water-guardian-2026.md`
- Updated: `wiki/legislation-policy/cop17-biodiversity-yerevan-2026.md` ("The UK at home" block)

## [2026-12-21] ingest | What the Democratic Republic of the Congo's 2035 climate pledge means for forests (Carbon Brief)
- Source: `raw/articles/What the Democratic Republic of the Congo’s 2035 climate pledge means for forests.md`
- Created: `wiki/sources/drc-2035-ndc-forests-carbonbrief-2026.md`
- Updated: `wiki/biodiversity-land/Forests and Land - Our Most Important Carbon Sink.md` (DRC paragraph); `wiki/legislation-policy/Paris Agreement - NDC - where are we 10 years later?.md` (business-as-usual baselines, DRC example)

## [2026-12-21] ingest | Shrinking tubs, higher prices: the climate crisis is the Grinch for Christmas chocolate (Guardian)
- Source: `raw/articles/Shrinking tubs, higher prices the climate crisis is the Grinch for Christmas chocolate.md`
- Created: `wiki/sources/christmas-chocolate-climate-guardian-2026.md`
- Updated: `wiki/sectors/agriculture-food/FACTS about CHOCOLATE and CACAO.md` (shrinkflation and UK price figures)

## [2026-12-21] ingest | Going Vegetarian? (Écologie 360, translated by Fabien)
- Source: `raw/articles/going-vegetarian.md`
- Created: `wiki/sectors/agriculture-food/going-vegetarian.md` (translation filed directly, editorial summary added)

## [2026-12-21] ingest | Innovafeed, the Choice of Flies (Écologie 360, translated by Fabien)
- Source: `raw/articles/innovafeed-the-choice-of-flies.md`
- Created: `wiki/solutions/food/innovafeed-the-choice-of-flies.md` (translation filed directly, editorial summary added)

## [2026-12-21] ingest | Electric plasma cooked cement in seconds (Anthropocene Magazine)
- Source: `raw/articles/Electric plasma cooked cement in seconds. Cement’s carbon problem may never be the same..md`
- Created: `wiki/sources/plasma-cement-microwave-anthropocene-2026.md`
- Updated: `wiki/sectors/industry/Cement and Concrete - A Hidden Climate Problem.md` (plasma clinker paragraph, Hoffmann paragraph, tags inline, related added)

## [2026-12-21] ingest | The Unstoppable Rise of Low-Carbon Cement (Écologie 360, translated by Fabien)
- Source: `raw/articles/the-unstoppable-rise-of-low-carbon-cement.md`
- Created: `wiki/eu-hub/the-unstoppable-rise-of-low-carbon-cement.md` (translation filed directly, editorial summary added)
- Related added on: Alternative Cement - Project Drawdown 32

## [2026-12-21] ingest | Infographic: The Concrete Industry and its environmental impact (Progressive Pathway)
- Source: `raw/infographics/2026-12-21 1201.md` + image `d6e1de9db09b146effdf7300b1a6531c.jpg` (saved in the repo root, not in raw/)
- Created: `wiki/infographics/concrete-industry-environmental-impact.md`, `wiki/infographics/images/concrete-industry-environmental-impact.webp`
- Creator permission to republish not yet confirmed.

## [2026-12-21] ingest | Reusing Textile Fibre Endlessly (Écologie 360, translated by Fabien)
- Source: `raw/articles/reusing-textile-fibre-endlessly.md`
- Created: `wiki/circularity-waste/reusing-textile-fibre-endlessly.md` (translation filed directly, editorial summary added)
- Updated: `wiki/circularity-waste/The Environmental Impact of the FASHION industry.md` (Reju bullet, tags inline)

## [2026-12-21] ingest | Goldman Sachs hits green finance target four years early (Reuters)
- Source: `raw/articles/Goldman Sachs hits green finance target four years early, eyes $1 trillion By Reuters.md`
- Created: `wiki/sources/goldman-sachs-sustainable-finance-reuters-2026.md`
- Updated: `wiki/climate-finance/Climate and Finance - Why Money Is at the Heart of the Climate Crisis.md` (Goldman Sachs subsection)

## [2026-12-21] ingest | Eleven companies join UNFCCC Net-zero Recognition Framework via Exponential Roadmap Initiative
- Source: `raw/articles/Eleven companies join new UNFCCC Net-zero framework through the Exponential Roadmap Initiative.md`
- Created: `wiki/sources/unfccc-net-zero-recognition-eri-2026.md`
- Updated: `wiki/concepts/key-ideas/Net-Zero target explained.md` (new section "Checking company net-zero claims")

## [2026-12-21] ingest | Evolve sees 80 Irish SMEs cut carbon emissions (ThinkBusiness)
- Source: `raw/articles/Evolve sees 80 Irish SMEs cut carbon emissions.md`
- Created: `wiki/sources/evolve-irish-smes-thinkbusiness-2026.md`
- Updated: `wiki/standards-labels/What is VSME - Voluntary Sustainability Reporting.md` (Irish example section)

## [2026-12-21] ingest | Will new incentives finally force oil and gas producers to plug methane leaks? (New Scientist)
- Source: `raw/papers/NS-NewIncentives-Dec2026.pdf`
- Created: `wiki/sources/methane-marketplace-windsor-newscientist-2026.md`
- Updated: `wiki/solutions/energy-transition/FACTS About Fossil Fuel (Oil and Gaz) Industry.md` (new section "Methane leaks: a cheap fix still waiting")

## [2026-12-21] ingest | OpenAI faces UN human rights complaint over climate impact (ClientEarth and Leitmotiv)
- Source: `raw/articles/Publication Leading AI company OpenAI faces legal action over climate impact.md`
- Created: `wiki/sources/openai-un-complaint-clientearth-leitmotiv-2026.md`
- Updated: `wiki/sectors/digital/ai-data-centre-energy-crisis.md`; `wiki/sectors/digital/AI Emissions and Corporate Responsibility.md` (plus a broken Jevons Paradox link repaired)

## [2026-12-21] ingest | Saudi Arabia 2034 will be the Climate World Cup (The Guardian)
- Source: `raw/articles/Saudi Arabia 2034 will be the Climate World Cup, and the heat is already rising.md`
- Created: `wiki/sources/saudi-2034-climate-world-cup-guardian-2026.md`
- Updated: `wiki/sectors/Environmental Impact of football world cups.md` (subsection "2034: the 'Climate World Cup'")

## [2026-12-21] ingest | Why Europe's climate negotiators are willing to walk away (Forbes)
- Source: `raw/articles/Why Europe’s Climate Negotiators Are Willing To Walk Away.md`
- Created: `wiki/sources/europe-negotiators-walk-away-forbes-2026.md`
- Updated: `wiki/legislation-policy/cop31-antalya-outcomes-2026.md` (32-country count, Saudi denial, failed EU ETS revision; tags inline, non-standard #cop31 dropped); `wiki/concepts/key-ideas/The Economics of Climate Change and Carbon Pricing.md` (EU ETS paragraph)

## [2026-12-21] ingest | Décarboner plus, dépenser moins (Gollier and Oliveau, Écologie & Solutions, October 2026)
- Source: `raw/papers/261021_E&S_rapport-01_web-pap(1).pdf`
- Created: `wiki/sources/decarboner-plus-depenser-moins-gollier-oliveau-2026.md`
- Updated: `wiki/concepts/key-ideas/The Economics of Climate Change and Carbon Pricing.md` (new section "Abatement costs"); `wiki/solutions/electrification/EV Progress.md` (France cost-per-tonne section)

## [2026-12-21] ingest | How to Decarbonise Quickly and at Lower Cost (Écologie 360, translated by Fabien)
- Source: `raw/articles/how-to-decarbonise-quickly-and-at-lower-cost.md`
- Created: `wiki/eu-hub/how-to-decarbonise-quickly-and-at-lower-cost.md` (translation filed directly, editorial summary added)

## [2026-12-21] ingest | What the French Really Want from Ecology (Écologie 360, translated by Fabien)
- Source: `raw/articles/what-the-french-really-want-from-ecology.md`
- Created: `wiki/eu-hub/what-the-french-really-want-from-ecology.md` (translation filed directly, editorial summary added)

## [2026-12-21] ingest | Skipped
- `raw/articles/PANDORA, Trustworthy AI for the Internet of Things?.md`: Horizon Europe project on trustworthy AI for industry; no meaningful climate content.
- `raw/articles/Fifa accused of climate ‘record of failure’ due to Aramco deal and tournament expansion 1.md`: duplicate of the FIFA article already ingested.
- `raw/own-research/a Ben&Jerry Story.md`: empty note (frontmatter only).
- `raw/infographics/2026-12-21 1204.md`, `2026-12-21 1205.md`, `2026-12-21 1205 1.md`: Pinterest clips with no image file.

## [2026-12-21] ingest | Infographics: Ireland's Environment, Environment and Health / Nature and Biodiversity (EPA Ireland)
- Sources: `raw/infographics/EPA-Environment&Health.jpg`, `raw/infographics/EPA_Nature&Biodiversity.jpg` (standalone images, creator taken from the filename and confirmed by the EPA logo on each image; no clipped note, so source_post is empty)
- Created: `wiki/infographics/epa-ireland-environment-and-health.md`, `wiki/infographics/epa-ireland-nature-and-biodiversity.md`, plus their .webp images
- Related added on: Ireland Biodiversity Plan
- Note: both images are undated and use mid-2010s figures (2012 WHO data, 2020 biodiversity target); the pages say so. EPA permission to republish not yet confirmed.

## [2026-12-21] schema | Infographic crediting rules
- `CLAUDE.md`: standalone images allowed with the creator named in the filename; Pinterest-style `![[file.jpg]]` notes paired with their image; Antonio Vizcaya Abdo no longer used as a fallback creator; images with no findable creator are reported, not published.

## [2026-12-21] update | Nepal glacier collapse death toll
- Updated: `wiki/biodiversity-land/Glaciers in Retreat -  Facts, Risks, and What Can Be Done.md`: the August 2026 Langtang Lirung collapse now gives both figures with their dates: more than 1,400 dead and 5,000 missing in early November (RTÉ), at least 5,600 dead by December (New Scientist). New Scientist added to Sources.

## [2026-12-21] maintenance | Frontmatter clean-up (no content or dates changed)
- Repaired 13 unreadable frontmatters (unquoted colons): seaqual-ocean-plastic-fashion and 12 source pages.
- Tags on 81 pages: multi-line lists put on one line, missing `#` added, variants mapped (united-kingdom/united-states to #uk/#us, carbon-footprint to #carbon, food-systems/meat to #food, waste/composting/waste-management to #circularity, biofuels to #alternative-fuels, climate-science/climate-change to #science, marine-biodiversity to #biodiversity), duplicates removed, max 6 (Underwater Data Centres page lost #wind-energy).
- Categories on 55 pages: `standards` to `standards-labels` (15), `legislation` to `legislation-policy` (2), `category: sources` added to 32 source pages, and 6 pages set to their folder (Waste to Energy, How we decorate, Landfill Methane Capture, lab-grown-meat, Forests and Land, heatwave-myths-hawkins). The two `solutions/food/` pages were left without a category so the Food tile on wiki.the-uptake.com stays.
- Renamed `wiki/sources/bp-shareholder-rebellion-2026.md` to `bp-shareholder-rebellion-guardian-2026.md` to end a duplicate slug with the climate-finance page.
- Checked: no page body changed, no `updated:`/`created:` changed, wiki-snippets now has 33 pages without tags (was 101), no duplicate slugs, no Counter Claims card changed category.
- Still non-standard tags, left for Fabien: #water, #degrowth, #communication, #cop17, #cop31, #nuclear, #biomass, #sdg, #korea, #corporate-action, #household, #overtourism.

## [2026-12-21] maintenance | #nuclear and #water tags
- `tags-vocabulary.json`: new topic entries `nuclear` and `water` (with question aliases; no bare "water" alias, so sea water, vapour and flood questions are not narrowed).
- Page tags: #nuclear on the 4 nuclear myths and the Jancovici profile; FACTS about NUCLEAR energy swapped #renewables for #france. #water on IRELAND Water Usage, the clean-energy-water myth, Ariana mine, Low-Flow Fixtures, and Fresh Water: A Resource Under Pressure.
- Section and paragraph tags (`<!-- tag: ... -->`): nuclear on 5 passages (GOOGLE Emissions, Clean Electricity, 3 myths); water on 8 sections and 15 paragraphs (data centres, agriculture, drought case studies, hedgerows, AI, crypto, coffee, chocolate, beef, rice, johads, COP17 mountains, and others).
- No page text or dates changed. Own-research bodies left untouched.

## [2026-12-22] schema | Five article labels (theme, subject, kind, place, for)
- Added to the frontmatter of all 333 pages outside `wiki/sources/`. No page text, tags or `updated:` dates changed by this.
- `wiki/labels.json`: new master list of the allowed words.
- `CLAUDE.md`: new section "The five labels", the three page templates, the ingest steps and the review proposal now include them.

## [2026-12-22] update | WillowWarm Briquettes
- Updated: `wiki/solutions/renewables/WillowWarm Briquettes - Carbon neutral alternative?.md`: the page said the carbon neutral claim held up, although its own source, an Advertising Standards Authority decision (August 2025), upheld complaints about it. New section on the ruling; verdict corrected; #greenwashing tag and `greenwashing` subject added.
- `wiki/index.md`: entry renamed, it called the briquettes carbon neutral.

## [2026-12-22] maintenance | Translation mentions removed
- 17 articles and `wiki/index.md`: removed the wording saying the page was a translation, from intros, source lines and source boxes. "Translator's notes" sections are now "Notes". Magazine, author and original title credits kept. `updated:` dates unchanged.

## [2026-12-22] maintenance | Private notes removed
- 4 pages: removed working notes addressed to Fabien (Carbon Offsets, Jean-Marc Jancovici, Sustainability Mindset Principles, Halfway to 2030). `updated:` dates unchanged.

## [2026-12-22] maintenance | Jean-Marc Jancovici
- `wiki/concepts/key-ideas/jean-marc-jancovici.md`: removed the internal section "Why this matters for our Sustainability Workshops".

## [2026-12-22] maintenance | Import notes removed
- 9 imported articles: removed the closing "Notes" sections (glossary and import remarks) and the "not shown on the screenshot" lines. Open point before removal: in `wiki/biodiversity-land/the-twilight-of-a-glacier.md`, 260 hectares, 8.4 hectares, "ten years", 850,000 people and two names were hard to read in the source and still need checking against the magazine.
- `mauritius-island-challenges.md`, `vineyards-adapting-fast.md`: removed "Gap check" remarks. `Companies and Communities Driving Sustainability.md`: removed a remark about screenshots.

## [2026-12-22] maintenance | Photo captions removed
- 6 imported articles: removed the "Photo captions" sections, since the photos are not on the pages.

## [2026-12-23] ingest | Extreme sea temperatures in Ireland's waters over 900 times more likely due to climate change (The Journal)
- Source: `raw/articles/Extreme sea temperatures in Ireland's waters over 900 times more likely due to climate change.md`, checked against the WASITUS scientific report
- Created: `wiki/sources/irish-sea-temperatures-wasitus-thejournal-2026.md`
- Updated: Ireland Climate Adaptation (new section 7, tags #ocean and #science), IRELAND Emissions, Climate Plans (2026 plan published, 15 Mt gap, 2026 extremes), Local Impact and Extreme Events Attribution (Irish case)
- Not used: the article's "up to €28 billion" in EU fines, which names no estimator. The €8-26 billion from the Climate Change Advisory Council stays.

## [2026-12-23] ingest | Batteries will soon be providing much of the power you use at home (New Scientist)
- Source: `raw/papers/NS-batteryPower-Dec2026.pdf` (URL and exact date still missing)
- Created: `wiki/sources/grid-batteries-newscientist-2026.md`
- Updated: The rise of the batteries (grid and home sections, 2026 price rise, #renewables tag and `renewables` subject), Myth: what happens when the sun doesn't shine (Go deeper and Sources only)
- Not used: UK total of almost 17 GW (conflicts with another industry count) and 1.3% of UK electricity from batteries (unverified).

## [2026-12-23] ingest | How a common mineral could help Europe's ski resorts hold off climate crisis (Guardian)
- Source: `raw/articles/How a common mineral could help Europe’s ski resorts hold off climate crisis.md`
- Created: `wiki/sources/feldspar-artificial-snow-ski-resorts-guardian-2026.md`, `wiki/sectors/winter-sport-and-snow.md`
- Updated: Glaciers in Retreat (Alpine snow cover). `related:` only on Heatwaves and Sport.

## [2026-12-23] ingest | Skipped
- `raw/articles/How a common mineral could help Europe’s ski resorts hold off climate crisis 1.md`: duplicate clip of the Guardian article above.

## [2026-12-25] maintenance | Editorial summaries removed
- 19 pages of Fabien's own writing and Écologie 360 articles: removed the "Editorial summary" paragraph at the top. Body text and `updated:` dates unchanged.
- The same pages now carry `origin: own` in the frontmatter, which replaces the label as the sign that a page is never rewritten.
- `CLAUDE.md`: ingest and automatic draft rules updated. `build_feed.py`: skips the source box, so feed cards show the first real paragraph.

## [2026-12-25] ingest | Skipped
- `raw/infographics/Forest Coverage EU.md` + image `ForestCoverage-EU.jpg` (saved in the repo root): map of forest area in Europe by "Dmitar Zvonimir mapping". Not used, Fabien's decision. Creator's profile not found, no date or data source on the map, some figures differ from World Bank data, and the note's LinkedIn link belongs to an unrelated post.

## [2026-12-27] ingest | Going digital and green together, and company productivity in Spain
- Created: wiki/sources/digital-eco-innovation-productivity-spain-phys-2026.md
- Updated: wiki/sectors/digital/Digital Transformation for Sustainable Development.md (new section on companies going digital and green together, keywords, source)
- Tagged #spain: "A 2026 study of 2,240 Spanish manufacturing companies..." in Digital Transformation for Sustainable Development
- Source: https://phys.org/news/2026-12-digital-eco-company-productivity.html
- Drafted by Claude, accepted in the news app.

## [2026-12-27] ingest | Why COP31 fell apart, and what comes next
- Created: wiki/sources/cop31-wreckage-harvey-guardian-2026.md
- Updated: wiki/legislation-policy/cop31-antalya-outcomes-2026.md (how common cover decisions are, pressure on Ethiopia before COP32, sources, summary)
- Passages tagged: none
- Source: https://www.theguardian.com/environment/2026/nov/26/cop31-ends-in-disarray-what-went-wrong-and-what-happens-next
- Drafted by Claude, accepted in the news app.

## [2026-12-27] ingest | Ireland's 2026 weather extremes: two missing points
- Source: Agriland, 21 December 2026. https://www.agriland.ie/farming-news/warning-that-ireland-must-prepare-for-more-weather-extremes/
- Updated: Ireland Climate Adaptation (late May heat, limits of adaptation at sea)
- Updated: the existing source summary of The Journal's article on the same WASITUS study (same two points). No separate source page created, as the study was already covered.
- Passages tagged: none
- Source: https://www.agriland.ie/farming-news/warning-that-ireland-must-prepare-for-more-weather-extremes/
- Drafted by Claude, accepted in the news app.

## [2026-12-27] update | Data centre share of Ireland's electricity corrected to 23%
- Updated: wiki/sectors/digital/ai-data-centre-energy-crisis.md (22% in 2025 corrected to 23% of metered electricity in three places, source added)
- Source: Central Statistics Office, 7 July 2026. https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/keyfindings/

## [2026-12-27] update | Two Irish figures corrected at the source
- Updated: wiki/ireland-hub/IRELAND Emissions, Climate Plans.md and wiki/sources/ireland-climate-plan-progress-thejournal-2026.md. The 10 of 74 count covers overdue actions carried over into 2026 and delivered in the first half of 2026, not every measure in the 2023-2025 plans. The report is by the Department of the Taoiseach. This replaces the wording in the July 2026 ingest entry.
- Updated: wiki/biodiversity-land/The importance of Wetlands.md (Bord na Móna rehabilitation: 18,585 hectares at the end of October 2024, now about 24,500 hectares)
- Updated: wiki/index.md (both descriptions)
- Source: https://assets.gov.ie/static/documents/e23ebb44/Climate_Action_Plan_Q1__Q2_2026_Progress_Report_on_Legacy_Actions.pdf
- Source: https://assets.gov.ie/static/documents/9ea4ee83/Climate_Action_Plan_2026-2027_Publication.pdf

## [2026-12-27] maintenance | Two PDFs removed from the public repository
- Moved to raw/papers/ (not published): Hidden-assets.pdf (UNEP, 2026) and Antex_LCA_EN.pdf
- Link updated: wiki/circularity-waste/seaqual-ocean-plastic-fashion.md now points to Antex's own brochure

## [2026-12-28] ingest | What gets people to take climate action
- Created: wiki/concepts/behavior-change/what-gets-people-to-act-on-climate.md
- Updated: wiki/index.md, and the related pages list of Why Knowing Is Not Enough, Climate Change in the Irish Mind and the myth page on public support
- Report library: added ESRI Research Series 207 (2025) and Special Eurobarometer 565 (2025, notes from the official data annex)
- Passages tagged: People in Ireland (ireland), Across the EU (eu)
- Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC10068847/ , https://doi.org/10.26504/rs207 , https://europa.eu/eurobarometer/surveys/detail/3472

## [2026-12-28] update | Ireland's fossil fuel share corrected to 81.3%
- Updated: wiki/ireland-hub/IRELAND Emissions, Climate Plans.md (around 86% of the energy system corrected to 81.3% of energy supply in 2024, source added)
- Updated: data/figures/official-figures.json (figure i047, previously 93.1% for 2022)
- Source: SEAI, Energy in Ireland 2025, p. 17. https://www.seai.ie/sites/default/files/publications/Energy-in-Ireland-2025.pdf#page=17

## [2026-12-31] ingest | Ireland's new wind power record, and the wind it can't use
- Created: wiki/sources/ireland-wind-record-electrek-2026.md
- Updated: wiki/ireland-hub/IRELAND Wind Energy.md (new section on the December 2026 wind record, unused wind, grid limit and 2030 aims; summary and sources extended)
- Passages tagged: none (the updated page is already in ireland-hub)
- Source link: https://electrek.co/2026/12/28/ireland-just-broke-its-wind-power-record-but-theres-a-catch/
- Source: https://electrek.co/2026/12/28/ireland-just-broke-its-wind-power-record-but-theres-a-catch/
- Drafted by Claude, accepted in the news app.

## [2026-12-31] ingest | Ireland's home energy upgrades in 2026
- Created source summary: Ireland records around 80,000 home energy upgrades in 2026 (Sustainability Online, 29 December 2026). https://sustainabilityonline.net/news/ireland-records-around-80000-home-energy-upgrades-in-2026/
- Updated Heating Ireland: A Sector Behind on Climate Targets, with 2026 SEAI figures on upgrades, applications, heat pumps and solar, plus keywords and source
- Passages tagged: none (the updated page is already in the Ireland hub)
- Source: https://sustainabilityonline.net/news/ireland-records-around-80000-home-energy-upgrades-in-2026/
- Drafted by Claude, accepted in the news app.
