# Denmark (DK): main drinking-water source per municipality

Output: `data/search/DK.csv`, 99 rows, one per GISCO LAU 2021 unit (the 98 kommuner plus Christiansø, which is a
separate LAU unit). Build: `python data/search/DK/build_dk_search.py` (all statements, quotes and URLs are in that
script; edit it, not the CSV). Leads: `DK/leads.md`. Reuse terms: `DK/reuse.csv`.

## Why this search

Denmark used to be typed per supply area from the GEUS Jupiter waterworks water types. GEUS's terms
(https://data.geus.dk/geusmap/terms_20140620.pdf) forbid publishing or passing on Jupiter data, even processed,
without written consent, so that layer was removed on 2026-12-29 and Denmark fell back to a labelled national
groundwater average. This file replaces the average with each municipality's own public statement. **No Jupiter data
was used in any form** (no PCJupiter download, no data.geus.dk WFS/WMS, no map viewer, no
`points_dk_jupiter.parquet`, no sites that only republish Jupiter). Some municipal pages link to Jupiter for the
analyses of single waterworks; those links were not followed.

## Result

| Status | Count |
|---|---|
| found | 86 |
| no source found | 13 |

Sourced population: **92%** (5.36 M of 5.84 M, POP_2021).

| Category | high | medium | low | Total |
|---|---|---|---|---|
| Groundwater | 15 | 41 | 29 | **85** |
| Desalinated seawater | 1 | 0 | 0 | **1** (Christiansø) |

No municipality was typed Surface water, Bank filtration or Mixed: every statement found names groundwater (wells,
boreholes, well fields, chalk or sand aquifers). No row is region-wide (no register was read by script).

Confidence:

- **high** (16): the municipality's own words that all or most of its drinking water is groundwater, e.g. Herning
  "Alt drikkevand i kommunen er grundvand", Lyngby-Taarbæk "kommer alt drikkevandet fra grundvand", Hjørring
  "Størstedelen af drikkevandet ... er grundvand", Køge, Syddjurs, Stevns, Lemvig, Gribskov, Assens, Hedensted.
- **medium** (41): the municipality's plan or page says its waterworks abstract groundwater, or that the supply is
  and "continues to be" based on groundwater (fortsat baseret på), without saying "all".
- **low** (29): a utility's statement applied to the municipality it serves ("utility-level" in `notes`), or a plan
  goal only (Norddjurs: "skal baseres på grundvand"), or a statement about part of the municipality (Svendborg).

## Main sources

| Source | URL | Used for |
|---|---|---|
| HOFOR ("Vores drikkevand kommer fra grundvand") + its list of eight municipalities | https://www.hofor.dk/privat/vand/bliv-klog-paa-drikkevandet/det-indeholder-drikkevandet/ ; https://www.hofor.dk/nyhed/nu-kan-du-stemme-til-hofors-forbrugervalg/ | København, Albertslund, Brøndby, Dragør, Herlev, Hvidovre, Rødovre, Vallensbæk |
| Novafos, joint supply for Ballerup, Egedal and Frederikssund | https://novafos.dk/drikkevand/vi-fremtidssikrer-vandforsyningen | Ballerup, Frederikssund |
| Fors A/S responsibility report 2023 | https://www.fors.dk/media/y3xjw1wj/ledelses-og-ansvarlighedsrapport_wcag.pdf | Holbæk, Lejre |
| Municipal vandforsyningsplaner, kommuneplaner, grundvandsredegørelser and drinking-water pages | one per municipality (e.g. Herning, Køge, Syddjurs, Stevns, Gentofte, Kolding) | 55 municipalities |
| Other utilities' own pages (Aarhus Vand, VandCenter Syd, Aalborg Forsyning, DIN Forsyning, Energi Viborg, Silkeborg Forsyning, Vestforsyning, Kalundborg Forsyning, Bornholms Energi & Forsyning, ...) | in each row | 18 municipalities |
| Christiansø's own site ("desalinated water from the Baltic Sea (approx. 80%) and water from wells (approx. 20%)") | https://www.christiansoe.dk/en/life-on-the-island/green-christiansoe/ | Christiansø |

## Points the merge should know

- **Christiansø** (LAU 411, 90 people) is `Desalinated seawater`, water body `Baltic Sea`: about 80% reverse-osmosis
  water from the Baltic, 20% local wells. Earlier it used rainwater basins (surface water).
- **Kalundborg / Tissø:** Kalundborg Forsyning takes 4 million m3/year from Tissø, but as process water for
  industry; its drinking water (3.5 million m3) comes from 21 boreholes at Deigvad. Typed Groundwater.
- **Sjælsø Vandværk** (Novafos, supplying Rudersdal, Hørsholm, Gentofte, Lyngby-Taarbæk, Fredensborg) has well fields
  along the Sjælsø shore. No official source calls it bank filtration (only a public consultation comment mentions
  "boreholes on the lake shore"), so it stays Groundwater under the reading rules.
- **Utility-level rows (30):** København, Albertslund, Brøndby, Dragør, Herlev, Hvidovre, Rødovre, Vallensbæk (HOFOR),
  Ballerup, Frederikssund (Novafos), Holbæk, Lejre (Fors), Aarhus, Odense, Aalborg, Esbjerg, Viborg, Silkeborg,
  Skanderborg, Holstebro, Hillerød, Hørsholm, Tårnby, Faxe, Kalundborg, Ringsted, Lolland, Kerteminde, Billund,
  Brønderslev. Several of these municipalities also have private waterworks the statement does not cover; all are
  groundwater wherever the municipality says anything, but the rows are `low`.
- **Old plans:** some statements come from plans whose period has ended (Køge 2010-2021, Guldborgsund 2010-2021,
  Glostrup 2013, Sønderborg 2014-2022, Varde 2013-2023, Ringkøbing-Skjern 2017-2023). The year column gives the plan's
  year.
- **Quotes** are in the working CSV only (release archives exclude `data/search`). Quotes from two-column PDFs
  (Gladsaxe, Guldborgsund, Syddjurs, Mariagerfjord, Ærø, Fors) were read by eye where the text extraction interleaves
  the columns.

## No source found (13 municipalities, 0.48 M people)

Frederikshavn, Haderslev, Skive, Vejen, Furesø, Jammerbugt, Tønder, Vesthimmerlands, Nyborg, Sorø, Ishøj, Struer,
Morsø. Each row's `notes` lists what was tried. Their pages describe the waterworks (counts, permits, pesticide
findings) without saying where the water comes from, or could not be read by script (Nyborg's municipal plan,
Furesø's 2016 plan link). These keep the labelled national average on the map. A national statement ("Danish drinking
water is almost only groundwater", found on many of these sites) was never used as a municipality value.

## Reuse terms

`DK/reuse.csv` has one row per source name (77). Found rows by `reuse`:

| reuse | found rows |
|---|---|
| not stated | 84 |
| not allowed | 2 |

- **not allowed:** Fors A/S, Ledelses- og ansvarlighedsrapport 2023 ("Alle rettigheder forbeholdes Fors A/S"),
  behind Holbæk and Lejre. Only the fact "groundwater" is taken from it; both municipalities could be re-sourced from
  their own plans.
- **not stated:** each cited page or PDF was scanned by script for licence, copyright or terms text and none was
  found; separate terms pages were opened only for DIN Forsyning ("Regler og vilkår") and Roskilde ("Om
  hjemmesiden"), and neither says anything about reuse. No open licence was found on any source.

## Checks

`python data/search/validate_countries.py --require-leads DK`: ALL OK (99 of 99 list units, 9 checked leads).
Every `found` row's quoted Danish wording was checked by script against the page as downloaded on 2026-12-29; the
only mismatches are quotes taken from the second URL named in `notes` (HOFOR's municipality list), quotes from
two-column PDFs (checked by eye) and English paraphrases.
