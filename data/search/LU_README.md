# Luxembourg (LU) — drinking-water source search

## Summary

- **Communes (GISCO LAU 2021):** 102 (`data/search/LU/municipalities.csv`), 634,730 people.
- **Status:** 66 `found` (78% of population), 36 `needs check`.
- **Found:** 36 `Groundwater` (13 `medium`, 23 `low`) and 30 `Surface water` (9 `medium`, 21 `low`).
  - **Luxembourg City (`0304`):** its 2024 service report gives "70% des sources captées appartenant à la Ville et à 30% du SEBES", and the chart "Fourniture des sources en 2024" gives SEBES 30.3%.
  - **10 autonomous communes:** Ettelbruck, Diekirch, Echternach, Redange-sur-Attert, Bettendorf, Beckerich, Weiler-la-Tour, Waldbillig, Heffingen and Reisdorf. The AGE dataset marks each as "non affiliée à un syndicat d'eau" with own resources and no outside supply. Infocrise defines such communes as supplied "exclusively from their own springs and wells".
  - **23 SES communes (follow-up, 2026-12-22):** the Syndicat des Eaux du Sud says "Environ un tiers de notre eau potable provient du barrage d'Esch-sur-Sûre (SEBES)"; the rest is spring water from the Luxembourg Sandstone and three boreholes (https://www.ses-eaux.lu/online/www/navMain/12/43/FRE/index.html). The SES's 2019 brochure (hosted by Dippach) said about 40% SEBES, and 2016 volumes suggested nearer half. The groundwater majority is therefore narrow, and all 23 are `low`. Kehlen is not in the SES member list; the layer gives SES as its syndicate.
  - **32 communes without resources of their own (follow-up, 2026-12-29)** take their syndicate's mix:
    - 20 DEA communes: `Surface water`, `low`. The DEA's 2024 report gives "62 % de l'eau potable provient du SEBES" and 38% own production; the 2023 report gave 55% SEBES.
    - 8 SIDERE communes: `Surface water`, `medium`. SIDERE's resources chart gives SEBES 77.47%, VGW Konz 9.09% and its own boreholes 13.43%.
    - Mondorf-les-Bains and Schengen (SESE): `Groundwater`, `medium`. The SESE supplies them from its own boreholes in the Muschelkalk (Mondorf-les-Bains brochure).
    - Walferdange (`medium`) and Kopstal (`low`), SEC: `Surface water`. The SEC distributes water it buys from SEBES (Walferdange's PAG, Kap. 8).
  - SEBES water is treated water of the Lac de la Haute-Sûre, topped up from boreholes only when demand exceeds the plant (infocrise.public.lu).
- Built by `python data/search/LU/apply_sources.py`.

## Source

The AGE dataset "Syndicats d'eau potable" (data.public.lu, CC0, layer `Trinkwassersyndikate`) gives, for each commune:
- the syndicate (`SYNDICAT`);
- whether the commune has its own resources (`SOUR_PROP`);
- whether it receives water from outside (`APPROV_EXT`).

Each 2021 LAU polygon was matched to a dataset polygon by a representative point. Wahl and Waldbredimus, merged since 2021, take their successor's group. Every row was rechecked against a fresh download on 2026-12-21: 102 of 102 match.

## Still open (36 `needs check`, about 137,000 people)

These communes have resources of their own and also take water from a syndicate (semi-autonomous), or take water from outside without a syndicate. No published table gives the share of each commune's own water: 10 in SEBES/SEC, 10 in DEA, 8 in SIDERE, and 9 without a syndicate.

| Syndicate | Communes | Note |
|---|---|---|
| SEBES / SEC | 12 | Centre: Hesperange, Strassen, Mersch, Walferdange. |
| DEA | 29 | North (Ardennes). |
| SIDERE and SESE | 18 | East and south-east. |
| No syndicate, own resources plus outside supply | 9 | |

Settling them needs one of these:
- the delivery table of each syndicate per commune (SEBES committee minutes, syndicate annual reports);
- the commune reports that state "x% SEBES".

A commune whose report states a SEBES share above 50% would be `Surface water`.

## Gain

The map's `LU` row currently has no original value (coverage gain_pct 0.133). With this file, 11 communes and about 162k people get a sourced value, and the other 91 keep the average.
