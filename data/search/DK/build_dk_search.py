"""Denmark: write data/search/DK.csv from the statements below.

    python data/search/DK/build_dk_search.py

Denmark's per-waterworks register (GEUS Jupiter) may not be redistributed, so it is not used here in any form. The
file is filled from each municipality's own statements (vandforsyningsplan, drikkevand pages) and from the main
utility's statements, each applied only to the municipalities it names as served.

Each statement in STATEMENTS gives the category, the quote, the source and the municipalities (by LAU name) it covers.
A municipality named by two statements keeps the first one. Municipalities named by no statement are written as
`no source found`.
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "DK.csv"
COLS = ["country", "lau_id", "municipality", "population", "current_category", "current_value_type",
        "found_category", "confidence", "evidence", "source_name", "source_url", "year", "status", "notes",
        "water_body", "water_body_lat", "water_body_lon"]

GW = "Groundwater"

def one(name, confidence, evidence, source_name, source_url, year, notes=""):
    """A statement for one municipality."""
    return dict(names=[name], category=GW, confidence=confidence, evidence=evidence, source_name=source_name,
                source_url=source_url, year=year, notes=notes)


# dict keys: names (LAU names), category, confidence, evidence, source_name, source_url, year, notes
STATEMENTS = [
    dict(names=["Gladsaxe"], category=GW, confidence="medium",
         evidence="Gladsaxe draft water-supply plan 2026: 'water is abstracted from boreholes spread around the "
                  "waterworks' (vand indvindes fra boringer fordelt omkring vandværkerne); Novafos' two local "
                  "waterworks, Bagsværd and Søborg, supply about 40% of the municipality's use, the rest comes from "
                  "Sjælsø Vandværk (Rudersdal) and HOFOR; 'at Søborg Vandværk the groundwater is treated in the "
                  "traditional way' (bliver grundvandet renset på traditionel vis).",
         source_name="Gladsaxe Kommune, Vandforsyningsplan 2026 (høringsudkast)",
         source_url="https://gladsaxe.dk/p/BMF-Filer/Hoeringsportal/Vandforsyningsplan2026_Hoering(1).pdf",
         year="2026", notes="the rest is bought from Sjælsø Vandværk and HOFOR, both groundwater works"),
    dict(names=["Frederiksberg"], category=GW, confidence="medium",
         evidence="Frederiksberg water-supply plan 2018: supply is run by Frederiksberg Vand, and 'HOFOR also supplies "
                  "water to Frederiksberg Kommune' (Endvidere leverer HOFOR vand til Frederiksberg Kommune); 'the most "
                  "important water body in Frederiksberg Kommune is the groundwater' (Den væsentligste vandforekomst i "
                  "Frederiksberg Kommune er grundvandet), abstracted from Frederiksberg Vand's boreholes in the "
                  "primary chalk aquifer.",
         source_name="Frederiksberg Kommune, Vandforsyningsplan 2018",
         source_url="https://www.frederiksberg.dk:443/media/g1nb1odz/vandforsyningsplan_december2018.pdf",
         year="2018", notes="local groundwater plus water bought from HOFOR (groundwater, see the HOFOR rows)"),
    dict(names=["København", "Albertslund", "Brøndby", "Dragør", "Herlev", "Hvidovre", "Rødovre", "Vallensbæk"],
         category=GW, confidence="low",
         evidence="HOFOR: 'Our drinking water comes from groundwater' (Vores drikkevand kommer fra grundvand). HOFOR "
                  "'supplies water and handles wastewater for Albertslund, Brøndby, Dragør, Herlev, Hvidovre, "
                  "København, Rødovre, Vallensbæk' (HOFOR leverer vand og håndterer spildevand til ...).",
         source_name="HOFOR, Det indeholder drikkevandet",
         source_url="https://www.hofor.dk/privat/vand/bliv-klog-paa-drikkevandet/det-indeholder-drikkevandet/",
         year="2026",
         notes="utility-level (HOFOR, the utility of the eight municipalities; list from "
               "https://www.hofor.dk/nyhed/nu-kan-du-stemme-til-hofors-forbrugervalg/, 2026); HOFOR pumps from 48 "
               "well fields to eight waterworks (https://www.hofor.dk/privat/vand/bliv-klog-paa-drikkevandet/"
               "saadan-producerer-hofor-drikkevand/)"),
    dict(names=["Aarhus"], category=GW, confidence="medium",
         evidence="Aarhus Vand, waterworks page: 'the task of our waterworks is to ensure that the pumped groundwater "
                  "undergoes simple treatment before the drinking water is sent into our network' (sikre at det "
                  "oppumpede grundvand gennemgår en simpel vandbehandling); each works draws from named well fields "
                  "(e.g. Bederværket from Beder, Vilhelmsborg and Ajstrup kildepladser).",
         source_name="Aarhus Vand, Vandværker",
         source_url="https://www.aarhusvand.dk/forbrug-og-byggeri/drikkevand/vandvaerker/", year="2026",
         notes="utility-level (Aarhus Vand, the municipality's main utility); smaller private waterworks not covered"),
    dict(names=["Kolding"], category=GW, confidence="medium",
         evidence="Kolding water-supply plan 'Vores Vand 2023-2031': 'the public waterworks in Kolding kommune "
                  "abstract groundwater from relatively great depth' (De almene vandværker i Kolding kommune "
                  "indvinder grundvand fra forholdsvis stor dybde); goal: drinking water 'shall be based on "
                  "groundwater that only undergoes simple treatment'.",
         source_name="Kolding Kommune, Vores Vand 2023-2031 (vandforsyningsplan)",
         source_url="https://kolding.dk/p/Politik/Politikker og strategier/V/VoresVand-2023-2031_webtilgaengelig_lowress.pdf",
         year="2023", notes=""),
    one("Aalborg", "low",
        "Aalborg Forsyning: 'The water in your tap comes directly from the groundwater' (Vandet i din hane kommer "
        "direkte fra grundvandet); only two of its 12 waterworks treat the water (aeration and filtration).",
        "Aalborg Forsyning, Hvad indeholder drikkevandet?",
        "https://www.aalborgforsyning.dk/vores-kvalitet/vores-drikkevand/hvad-indeholder-drikkevandet/", "2026",
        "utility-level (Aalborg Forsyning, the municipality's main utility); private waterworks not covered"),
    one("Nordfyns", "high",
        "Nordfyns Kommune: 'The drinking water in Nordfyns Kommune is based on groundwater, which is brought up from "
        "our underground and distributed via about 36 waterworks' (Drikkevandet i Nordfyns Kommune er baseret på "
        "grundvand).",
        "Nordfyns Kommune, Vandforsyning", "https://www.nordfynskommune.dk/borger/bolig-byggeri-og-energi/vandforsyning/",
        "2026"),
    one("Herning", "high",
        "Herning Kommune: 'All drinking water in the municipality is groundwater' (Alt drikkevand i kommunen er "
        "grundvand).",
        "Herning Kommune, Drikkevand og grundvand",
        "https://www.herning.dk/borger/byudvikling-byggeri-og-grundsalg/din-ejendom/el-vand-og-varme/drikkevand-og-grundvand",
        "2026"),
    one("Roskilde", "medium",
        "Roskilde Kommune: 'The groundwater is a quite central natural resource in Roskilde Kommune. It is the basis "
        "not only of our own drinking-water supply but also of large parts of the Copenhagen area' (Det er grundlaget "
        "for ikke blot vores egen drikkevandsforsyning, men også til store dele af Københavnsområdet).",
        "Roskilde Kommune, Grundvand og drikkevand",
        "https://www.roskilde.dk/da-dk/service-og-selvbetjening/borger/bolig-og-byggeri/dit-hus-og-din-grund/grundvand-og-drikkevand/",
        "2026", "Fors, the main supplier, abstracts its groundwater in Hornsherred (Lejre Kommune)"),
    one("Horsens", "medium",
        "Horsens Kommune: 'We use our clean groundwater as drinking water' (Vi bruger vores rene grundvand som "
        "drikkevand); 'at Rugballegård there is a large abstraction area that supplies half of Horsens town with "
        "drinking water'.",
        "Horsens Kommune, Grundvand og drikkevand", "https://horsens.dk/bolig/kloak-vandogmiljoe/grundvand", "2026"),
    one("Vejle", "low",
        "Vejle Kommune, '10 answers about drinking water': 'The waterworks add no chemicals to the water. The "
        "groundwater is aerated and filtered in a sand filter before it is sent to the consumers' (Grundvandet bliver "
        "iltet og filtreret i et sandfilter, inden det ledes ud til forbrugerne).",
        "Vejle Kommune, 10 svar om drikkevand",
        "https://www.vejle.dk/da/service-og-selvbetjening/borger/bolig-byggeri-og-forsyning/forsyning-og-energi/vand/grundvand-og-drikkevand/10-svar-om-drikkevand/",
        "2026", "general answer on the municipality's page; no share given"),
    one("Silkeborg", "low",
        "Silkeborg Forsyning: Hvinningdal Vandværk, 'our largest waterworks', 'supplies most of our water customers'; "
        "'the waterworks abstracts groundwater from 28-60 m depth' (Vandværket indvinder grundvand overordnet fra "
        "28-60 meters dybde); Gudenå Vandværk 'abstracts groundwater from 23-39 m depth from four boreholes'.",
        "Silkeborg Forsyning, Bliv klogere på vores vandværker", "https://www.silkeborgforsyning.dk/drikkevand/vandv%C3%A6rker",
        "2026", "utility-level (Silkeborg Forsyning, the town's utility); private waterworks not covered"),
    one("Slagelse", "medium",
        "Slagelse Kommune, water-supply page: 'Is chlorine or chemicals added to the drinking water? No, the water "
        "from the tap is groundwater' (Nej, vandet fra vandhanen er grundvand); 'all drinking water for Korsør town "
        "is pumped from the ground more than 5 km from the coast'.",
        "Slagelse Kommune, Vandforsyning",
        "https://www.slagelse.dk/da/service-og-selvbetjening/bolig-og-byggeri/vand-og-kloak/vandforsyning/", "2026"),
    one("Gentofte", "high",
        "Gentofte water-supply plan 2024-2036: the present structure, 'where the production of drinking water is "
        "based on a combination of central and decentral abstraction of groundwater for treatment at the two public "
        "waterworks, Ermelundsværket in Gentofte Kommune and Sjælsø Vandværk in Rudersdal Kommune' (baseret på en "
        "kombination af central og decentral indvinding af grundvand).",
        "Gentofte Kommune, Vandforsyningsplan 2024-2036",
        "https://vandforsyningsplan.gentofte.dk/status-og-fremadrettet-arbejde/vandforsyningsstruktur/", "2024"),
    one("Næstved", "medium",
        "Næstved water-supply plan 2014-2024: 'In Næstved Kommune groundwater is abstracted from different types of "
        "aquifers. Most abstraction is from the chalk and in a few places from the sand aquifer' (I Næstved Kommune "
        "indvindes der grundvand fra forskellige typer grundvandsmagasiner. Hovedparten af indvindingerne foregår fra "
        "kalken).",
        "Næstved Kommune, Vandforsyningsplan 2014-2024 del 1",
        "https://www.naestved.dk/media/oc4fnxme/vandforsyningsplan_del1.pdf", "2014"),
    one("Odense", "low",
        "VandCenter Syd, the utility of Odense and Nordfyns: 'From the boreholes the groundwater is pumped to our "
        "waterworks, where we treat it so that it becomes drinking water' (Fra boringerne pumpes grundvandet til "
        "vores vandværker, hvor vi behandler det, så det bliver til drikkevand).",
        "VandCenter Syd, Vandværk", "https://www.vandcenter.dk/drikkevand/vandvaerk/", "2026",
        "utility-level (VandCenter Syd, 'your drinking-water and wastewater company in Odense and Nordfyns "
        "kommuner', https://www.vandcenter.dk/)"),
    one("Hjørring", "high",
        "Hjørring Kommune: 'Most of the drinking water in Hjørring Kommune is groundwater, which only needs simple "
        "treatment' (Størstedelen af drikkevandet i Hjørring Kommune er grundvand, som kun behøver en simpel "
        "vandbehandling).",
        "Hjørring Kommune, Vand (erhverv)", "https://hjoerring.dk/erhverv/miljoe/vand", "2026"),
    one("Skanderborg", "medium",
        "Skanderborg Forsyning, 'Where does the drinking water come from?': 'We take the drinking water from the "
        "ground ... In Skanderborg Kommune the water comes from 20-60 metres depth. We have 27 boreholes at our five "
        "waterworks' (I Skanderborg Kommune kommer vandet fra 20-60 meters dybde).",
        "Skanderborg Forsyning, Hvor kommer drikkevandet fra?",
        "https://www.skanderborgforsyning.dk/om-os/rundvisning-og-besoeg/hvor-kommer-drikkevandet-fra", "2026",
        "utility-level (Skanderborg Forsyning); the municipality also has 44 public waterworks in its plan"),
    one("Helsingør", "high",
        "Helsingør Kommune: the groundwater flows through deeper water-bearing layers of sand and chalk 'and it is "
        "from here that the waterworks in the municipality pump up the groundwater, treat it and send it to the "
        "users' (det er herfra vandværkerne i kommunen pumper grundvandet op, behandler det og leder det ud til "
        "brugerne).",
        "Helsingør Kommune, Drikkevand og grundvand",
        "https://www.helsingor.dk/borger/natur-og-miljoe/vand/drikkevand-og-grundvand", "2026"),
    one("Guldborgsund", "medium",
        "Guldborgsund water-supply plan 2010-2021: 54 public waterworks; 'abstraction is from about 167 active "
        "boreholes' (Indvindingen sker fra ca. 167 aktive boringer); 'the quality of the groundwater abstracted for "
        "drinking water varies in the municipality'; goal: supply based on clean groundwater with simple treatment.",
        "Guldborgsund Kommune, Vandforsyningsplan 2010-2021",
        "https://www.guldborgsund.dk/media/x4elnqzc/vandforsyningsplan_-plandel_endelig_net.pdf", "2011"),
    one("Køge", "high",
        "Køge water-supply plan 2010-2021: 'The water supply of Køge Kommune is based on abstraction of groundwater' "
        "(Vandforsyningen til Køge Kommune er baseret på indvinding af grundvand).",
        "Køge Kommune, Vandforsyningsplan 2010-2021",
        "https://www.koege.dk/p/Borger/Bolig%20og%20byggeri/Vandforsyningsplan-2010-2021.pdf", "2010",
        "superseded by the 2024 plan (not read)"),
    one("Lyngby-Taarbæk", "high",
        "Lyngby-Taarbæk municipal plan: 'In Lyngby-Taarbæk Kommune all the drinking water comes from groundwater' "
        "(I Lyngby-Taarbæk Kommune kommer alt drikkevandet fra grundvand).",
        "Lyngby-Taarbæk Kommune, Kommuneplan: Affald, vand og spildevand",
        "https://kommuneplan.ltk.dk/andre-planer/affald-vand-og-spildevand/", "2026"),
    one("Holstebro", "medium",
        "Vestforsyning: 'Vestforsyning covers 80 percent of the water supply in Holstebro Kommune' (Vestforsyning "
        "dækker 80 procent af vandforsyningen i Holstebro Kommune); each of its five waterworks has boreholes 'that "
        "abstract groundwater from tertiary sand deposits' (som indvinder grundvand fra tertiære sandaflejringer) or "
        "from quaternary sand deposits.",
        "Vestforsyning, Forsyningsområder og vandanalyser", "https://www.vestforsyning.dk/vand/forsyningsomraader/",
        "2026", "utility-level (Vestforsyning, 80% of the municipality's supply by its own statement)"),
    one("Aabenraa", "medium",
        "Aabenraa groundwater report for the municipal plan 2025: 37 public waterworks 'deliver most of the drinking "
        "water in Aabenraa Kommune'; of the groundwater abstraction (27.4 million m3 in 2023) 'field irrigation is by "
        "far the largest part at about 67%, while the waterworks' abstraction for drinking water is the second "
        "largest at 18% (Arwos and the other public waterworks)' (vandværkernes indvinding til drikkevand udgør den "
        "næststørste andel på 18 %).",
        "Aabenraa Kommune, Grundvandsredegørelse for Kommuneplan 2025",
        "https://aabenraa.dk/media/asef3olm/grundvandsredegoerelse-for-kommuneplan-2025.pdf", "2024"),
    one("Høje-Taastrup", "medium",
        "Høje-Taastrup water-supply plan: 'The largest supply is HTK Vand A/S, which with water imported from HOFOR "
        "supplies by far most citizens in the municipality (about 87%)'; 'the public waterworks in Høje-Taastrup "
        "Kommune abstract groundwater from the chalk aquifer' (De almene vandværker i Høje-Taastrup Kommune "
        "indvinder grundvand fra kalk-magasinet).",
        "Høje-Taastrup Kommune, Vandforsyningsplan: Grundvand",
        "https://vandforsyningsplan.htk.dk/vand-og-forbrug/grundvand", "2026",
        "the 87% figure is from https://vandforsyningsplan.htk.dk/forsyningsstruktur/oversigt-over-forsyningsstrukturen/"
        "forsyningsstruktur-i-htk; HOFOR's water is groundwater (see the HOFOR rows)"),
    one("Faaborg-Midtfyn", "high",
        "Faaborg-Midtfyn municipal plan 2019: 'The supply of drinking water from waterworks and private installations "
        "is today based on groundwater' (Forsyningen af drikkevand fra vandværker og private anlæg er i dag baseret "
        "på grundvand); 'All drinking water is based on groundwater' (Alt drikkevand er baseret på grundvand).",
        "Faaborg-Midtfyn Kommune, Kommuneplan 2019: Vandforsyning",
        "https://kommuneplan2019.fmk.dk/hovedstruktur-og-retningslinjer/tekniske-anlaeg-og-forsyning/vandforsyning/",
        "2019"),
    one("Hillerød", "low",
        "Hillerød Forsyning: 'The water that comes out of your taps we bring up from the underground, where the "
        "groundwater is formed' (Det vand, der kommer ud af dine vandhaner, henter vi op fra undergrunden, hvor "
        "grundvandet dannes); it treats water at St. Lyngby, Stenholt, Frederiksgade and Solrødgård waterworks and "
        "imports water from HOFOR's works at Slangerup.",
        "Hillerød Forsyning, Vand i Hillerød", "https://hfors.dk/vand/vand-hilleroed", "2026",
        "utility-level (Hillerød Forsyning, about 14,000 homes); private waterworks not covered"),
    one("Fredericia", "medium",
        "Fredericia Kommune's goals for groundwater and drinking water: 'the municipality's drinking-water supply "
        "continues to be based on a decentral supply with clean groundwater that only needs simple treatment' "
        "(Kommunens drikkevandsforsyning fortsat er baseret på en decentral forsyning med rent grundvand).",
        "Fredericia Kommune, Drikkevand og grundvand",
        "https://www.fredericia.dk/da/borger/affald-miljoe-vand/drikkevand-grundvand", "2026",
        "about a third of the water is imported from Tørskind Vork waterworks in Vejle Kommune"),
    one("Ringkøbing-Skjern", "medium",
        "Ringkøbing-Skjern water-supply plan 2017-2023: of the just under 75 million m3 abstracted in 2016, 'most of "
        "the groundwater abstracted in the municipality is used for field irrigation. The public water supplies "
        "together abstracted a little less than 6 million m3 of drinking water'; 'each borehole of the public "
        "waterworks has a catchment from which the waterworks abstract the groundwater' (hvorfra vandværkerne "
        "indvinder grundvandet).",
        "Ringkøbing-Skjern Kommune, Vandforsyningsplan 2017-2023",
        "https://www.rksk.dk/Files/Files/Borger/Affald-energi-miljo/Vand/Vandforsyningsplan_2017-2023_endelig.pdf",
        "2017"),
    one("Hedensted", "high",
        "Hedensted Kommune: 'In Hedensted Kommune (and almost all of Denmark) the supply of drinking water is, as "
        "something unique in the world, based solely on abstraction of groundwater' (I Hedensted Kommune ... er "
        "forsyningen med drikkevand ... udelukkende baseret på indvinding af grundvand).",
        "Hedensted Kommune, Drikkevand",
        "https://www.hedensted.dk/service-og-selvbetjening/affald-bolig-og-miljoe/vand-og-kloak/drikkevand", "2026"),
    one("Favrskov", "medium",
        "Favrskov Kommune: 'Most of the aquifers that Favrskov Kommune's water supplies abstract water from have a "
        "so-called poor chemical status. Drinking water sent to consumers from the waterworks always meets the limit "
        "values' (Hovedparten af de grundvandsmagasiner som Favrskov Kommunes vandforsyninger indvinder vand fra).",
        "Favrskov Kommune, Grundvandsressourcen i Favrskov Kommune", "https://favrskov.dk/en/node/1078", "2026"),
    one("Greve", "high",
        "Greve Kommune: 'Your drinking water comes from groundwater in the municipality' (Dit drikkevand kommer fra "
        "grundvand i kommunen); four private cooperative waterworks supply most citizens.",
        "Greve Kommune, Drikkevand er godt - men også lidt sårbart",
        "https://greve.dk/by-og-bolig/spildevand-el-vand-og-varmeforsyning/drikkevand-og-vandforsyning", "2026"),
    one("Varde", "medium",
        "Varde water-supply plan 2013-2023: 'Each borehole of the public waterworks has a catchment from which the "
        "waterworks abstract the groundwater' (hvorfra vandværkerne indvinder grundvandet); the municipality sets "
        "analysis programmes 'for all installations that abstract groundwater for purposes that require drinking-"
        "water quality'.",
        "Varde Kommune, Vandforsyningsplan 2013-2023",
        "https://vardekommune.dk/wp-content/uploads/2021/08/gaeldende_vandforsyningsplan_2013_-2023.pdf", "2013"),
    one("Kalundborg", "low",
        "Kalundborg Forsyning supplies about 6,150 customers in Kalundborg and nearby villages; drinking water is "
        "produced at Deigvad Vandværk: 'We take the groundwater from 21 boreholes spread over 4 well fields' (Vi "
        "henter grundvandet fra 21 boringer fordelt på 4 kildepladser); of 6.8 million m3 a year, '3.5 million m3 "
        "drinking water and 4 million m3 surface water from Tissø, which is used as process water in industry'.",
        "Kalundborg Forsyning, Om drikkevand", "https://www.kalundborgforsyning.dk/drikkevand/om-drikkevand", "2026",
        "utility-level (Kalundborg Forsyning, the town's utility); Tissø lake water goes to industry, not to drinking "
        "water, so it is not counted"),
    one("Egedal", "medium",
        "Egedal municipal plan 2025: 11 public water supplies abstract from their well fields (kildepladser); 'In "
        "Egedal about 7 million m3 of groundwater are pumped every year. About 25% of the water is used by citizens "
        "and businesses in the municipality and 75% is exported to the capital area' (I Egedal oppumpes der årligt "
        "ca. 7 mio. m3 grundvand); 98% of citizens are supplied from waterworks.",
        "Egedal Kommune, Kommuneplan 2025: Grundvand og drikkevand",
        "https://kommuneplan.egedalkommune.dk/vandkredsloebet/grundvand-og-drikkevand", "2025"),
    one("Rudersdal", "medium",
        "Rudersdal wastewater plan 2017, relation to the water-supply plan: 'To ensure good water quality the "
        "groundwater in Rudersdal Kommune is taken from deep chalk aquifers' (hentes grundvandet i Rudersdal Kommune "
        "fra dybtliggende kalkmagasiner); Rudersdal Forsyning (Novafos) abstracts from 13 boreholes near its three "
        "waterworks.",
        "Rudersdal Kommune, Spildevandsplan 2017: Forhold til vandforsyningsplanen",
        "https://spildevandsplan2017.rudersdal.dk/rammer-og-lovgivning/forhold-til-vandforsyningsplanen", "2017",
        "Birkerød Vandforsyning and Sjælsø Vandværk also supply parts of the municipality from boreholes in the chalk"),
    one("Allerød", "medium",
        "Allerød municipal water action plan 2015: below the sand aquifers 'lies the chalk aquifer, from which the "
        "primary drinking-water abstraction takes place' (Herunder ligger kalkmagasinet, hvorfra den primære "
        "drikkevandindvinding sker).",
        "Allerød Kommune, Kommunal Vandhandleplan 2015",
        "https://cdn.alleroed.dk/alleroedkommune/Media/638784154659999927/Vandhandleplan1for2015endeligversion.pdf",
        "2015"),
    one("Hørsholm", "low",
        "Hørsholm Kommune: 'Apart from a few properties and Kettinge town, the municipality's citizens are supplied "
        "with drinking water from Sjælsø Vandværk, which is owned and run by Novafos' (forsynes kommunens borgere med "
        "drikkevand fra Sjælsø Vandværk). Gentofte's water-supply plan describes Sjælsø Vandværk as a groundwater "
        "works 'with eight associated well fields in Rudersdal, Hørsholm, Fredensborg and Allerød'.",
        "Hørsholm Kommune, Søer, vandløb og drikkevand",
        "https://www.horsholm.dk/borger/affald-kloak-og-miljoe/natur-og-vand/soeer-vandloeb-og-drikkevand", "2026",
        "utility-level (Sjælsø Vandværk); groundwater from https://vandforsyningsplan.gentofte.dk/status-og-"
        "fremadrettet-arbejde/vandforsyningsstruktur/"),
    one("Esbjerg", "low",
        "DIN Forsyning: 'All drinking water is based on groundwater, abstracted from 10 well fields' (Alt drikkevand "
        "er baseret på grundvand, der indvindes fra 10 kildepladser); about 8.5 million m3 a year are distributed.",
        "DIN Forsyning, Produktion, analyser og regler",
        "https://dinforsyning.dk/drikkevand/produktion-analyser-og-regler/", "2026",
        "utility-level (DIN Forsyning, the utility of Esbjerg town, Ribe and Bramming, works incl. Esbjerg Vandværk); "
        "the municipality's own pages are behind a bot check and were not read; private waterworks not covered"),
    one("Randers", "medium",
        "Randers Kommune on its draft framework plan for groundwater protection (2026), covering all public water "
        "supplies: 'The purpose is to ensure that the drinking water in Randers Kommune can also in future be based "
        "on clean groundwater' (at drikkevandet i Randers Kommune også fremover kan være baseret på rent grundvand).",
        "Randers Kommune, Plan for beskyttelse af grundvandet kommer i høring",
        "https://www.randers.dk/nyheder/plan-for-beskyttelse-af-grundvandet-kommer-i-hoering/", "2026"),
    one("Viborg", "low",
        "Energi Viborg Vand: 'We deliver clean groundwater' (Vi leverer rent grundvand); 'Energi Viborg Vand pumps "
        "groundwater from 12 boreholes spread over three well fields' (pumper grundvand op fra 12 boringer fordelt på "
        "tre kildepladser).",
        "Energi Viborg, Om Energi Viborg Vand", "https://www.energiviborg.dk/vand/om-energi-viborg-vand/", "2026",
        "utility-level (Energi Viborg Vand, the municipality's one public waterworks company; 59 private public "
        "waterworks also supply the municipality, https://viborg.dk/borger/klima-og-naturbeskyttelse/vand/grundvand-"
        "drikkevand-spildevand-og-regnvand/drikkevand-og-drikkevandskvalitet/vandforsyningsomraader-og-vandvaerker/)"),
    one("Sønderborg", "medium",
        "Sønderborg water-supply plan 2014-2022, council vision: 'Sønderborg Kommune ensures a drinking-water supply "
        "that continues to be based on clean groundwater' (en drikkevandsforsyning, der fortsat baseres på rent "
        "grundvand).",
        "Sønderborg Kommune, Vandforsyningsplan 2014-2022 og bilag",
        "https://sonderborgkommune.dk/en/sites/default/files/2022-04/vandforsyningsplan_og_bilag.pdf", "2014"),
    one("Svendborg", "low",
        "Svendborg Kommune on the new boreholes in Holmdrup Skov (2026): the afforestation project's purpose 'is to "
        "protect the groundwater in an area where a large part of the municipality's drinking water is pumped up' "
        "(at beskytte grundvandet i et område, hvor en stor del af kommunens drikkevand pumpes op); the boreholes "
        "supply Skovmølleværket (11 boreholes).",
        "Svendborg Kommune, Nye drikkevandsboringer er åbnet i Holmdrup Skov",
        "https://www.svendborg.dk/nyheder/rent-drikkevand-starter-i-skoven/", "2026",
        "the municipal plan's groundwater page (kommuneplan.svendborg.dk) refused automated access"),
    one("Thisted", "medium",
        "Thisted Kommune: 'Most of the drinking water used in Thisted kommune comes from the many waterworks spread "
        "over the whole municipality'; 'Thisted Kommune continuously checks the groundwater that is pumped up by the "
        "waterworks and sent to the consumers as drinking water' (løbende kontrol af det grundvand, som pumpes op af "
        "vandværkerne og sendes ud til forbrugerne som drikkevand).",
        "Thisted Kommune, Grundvand og drikkevand",
        "https://www.thisted.dk/service-and-selvbetjening/natur-and-miljoe/grundvand-og-drikkevand", "2026"),
    one("Vordingborg", "medium",
        "Vordingborg municipal plan 2022, water supply: 'The drinking-water supply is based on clean groundwater "
        "with the least possible treatment' (Drikkevandsforsyningen er baseret på rent grundvand med mindst mulig "
        "behandling); the municipality's aquifers are of chalk and limestone (kalk og kridt).",
        "Vordingborg Kommune, Kommuneplan 2022: Vandforsyning",
        "https://kommuneplan-2022.vordingborg.dk/miljoe/grundvand/vandforsyning/", "2022",
        "stated among the plan's goals for the supply"),
    one("Mariagerfjord", "medium",
        "Mariagerfjord water-supply plan 2016-2026, status part: 'The waterworks in Mariagerfjord Kommune are "
        "responsible for the practical operation: pump up the groundwater, treat it if necessary, send it out to "
        "the consumers' (Vandværkerne i Mariagerfjord Kommune står for den praktiske drift: Pumper grundvandet op).",
        "Mariagerfjord Kommune, Vandforsyningsplan, status- og forudsætningsdel",
        "https://www.mariagerfjord.dk/media/3ckbioz5/vandforsyningsplan-status-og-forudsaetningsdel.pdf", "2016"),
    one("Tårnby", "low",
        "Tårnby Forsyning Vand: '1 waterworks, 10 abstraction boreholes'; 'Water supply: 0.8 million m3 are "
        "abstracted in Tårnby Kommune. 1.9 million m3 are bought from HOFOR' (0,8 mio. m3 indvindes i Tårnby "
        "Kommune. 1,9 mio. m3 købes hos HOFOR).",
        "Tårnby Forsyning, Fakta om Tårnby Forsyning Vand A/S",
        "https://taarnbyforsyning.dk/vand/fakta-om-taarnby-forsyning-vand-as-1", "2026",
        "utility-level; own water from groundwater boreholes (https://taarnbyforsyning.dk/vand/vandkvalitet-analyse: "
        "'Kvaliteten af grundvandsboringerne'); the bought water is HOFOR groundwater (see the HOFOR rows)"),
    one("Syddjurs", "high",
        "Syddjurs water-supply plan 2018-24: 'The drinking-water supply in Syddjurs Kommune is based on abstraction "
        "of groundwater' (Drikkevandsforsyningen i Syddjurs Kommune er baseret på indvinding af grundvand).",
        "Syddjurs Kommune, Vandforsyningsplan 2018-24", "https://syddjurs.dk/media/1s5fiuyh/vandforsyningsplan-2018-24.pdf",
        "2018"),
    one("Gribskov", "high",
        "Gribskov climate action planning framework 2023: 'The water supply in Gribskov Kommune is decentral, with 14 "
        "private waterworks that deliver drinking water to citizens in the municipality. About 2.6 million m3 of "
        "groundwater are abstracted for drinking water every year' (Der indvindes ca. 2,6 mio. m3 grundvand til "
        "drikkevand årligt).",
        "Gribskov Kommune, Climate Action Planning Framework (2023)",
        "https://cdn.gribskov.dk/gribskovkommune/Media/638337377602007727/CAPF%20Gribskov%20Kommune%20-%20Vedtaget%204.10.2023.pdf",
        "2023"),
    one("Assens", "high",
        "Assens Kommune, drinking-water page: most citizens are supplied from a public waterworks; 'Today almost all "
        "drinking water is made from groundwater. In most places in the municipality the groundwater is of good "
        "quality' (I dag fremstilles næsten alt drikkevand fra grundvand).",
        "Assens Kommune, Drikkevand", "https://www.assens.dk/borger/miljoe/drikkevand", "2026"),
    one("Lolland", "low",
        "Lolland Forsyning: 'Almost all our drinking water comes from the clean groundwater' (Stort set alt vores "
        "drikkevand kommer fra det rene grundvand).",
        "Lolland Forsyning, Viden om drikkevand", "https://lollandforsyning.dk/kunde/vand/viden-om-drikkevand/", "2026",
        "utility-level (Lolland Vand supplies about 15,800 households, about two thirds of the municipality's drinking "
        "water, https://lollandforsyning.dk/kunde/vand/dit-vand/)"),
    one("Fredensborg", "medium",
        "Fredensborg Kommune: Fredensborg Forsyning delivers water from its Endrup and Humlebæk waterworks and buys "
        "water from Sjælsø Vandværk; 'besides the abstraction of groundwater by the waterworks, Novafos also "
        "abstracts a considerable amount of water from 3 well fields in the municipality' (Udover indvindingen af "
        "grundvand fra vandværkerne).",
        "Fredensborg Kommune, Drikkevand og grundvand", "https://fredensborg.dk/borger/vand-og-natur/drikkevand-og-grundvand",
        "2026"),
    one("Ikast-Brande", "medium",
        "Ikast-Brande municipal plan 2025: the groundwater protection plan sets out the measures needed 'to ensure "
        "that the supply of clean drinking water can also in future be based on clean groundwater' (at forsyningen "
        "med rent drikkevand også i fremtiden kan baseres på rent grundvand).",
        "Ikast-Brande Kommune, Kommuneplan 2025: Grundvand og vandforsyning",
        "https://ikast-brande.dk/kommuneplan2025/om-planen/kommuneplanens-forudsaetninger/grundvand-og-vandforsyning",
        "2025"),
    one("Bornholm", "medium",
        "Bornholms Energi & Forsyning: 'On Bornholm we use groundwater as drinking water' (På Bornholm bruger vi "
        "grundvand som drikkevand); 'Your drinking water comes from the groundwater on Bornholm'.",
        "Bornholms Energi & Forsyning, Vores vand", "https://beof.dk/vores-vand/", "2026",
        "the utility supplies about 40% of the island's households; the statement is island-wide"),
    one("Middelfart", "medium",
        "Middelfart Kommune on its groundwater protection: 'We do this because we use the groundwater for drinking "
        "water, and we want our drinking water to be produced from the cleanest possible groundwater' (fordi vi "
        "bruger grundvandet til drikkevand); drinking water is delivered by 24 public waterworks.",
        "Middelfart Kommune, Grundvand og drikkevand", "https://middelfart.dk/bolig/grundvand-og-drikkevand", "2026"),
    one("Ringsted", "medium",
        "Ringsted Forsyning: 'In Ringsted we get all our drinking water from the groundwater. The natural groundwater "
        "undergoes simple treatment at the waterworks' (I Ringsted får vi alt vort drikkevand fra grundvandet).",
        "Ringsted Forsyning, Leveringsbestemmelser og vandkvalitet",
        "https://ringstedforsyning.dk/privat/vand/leveringsbestemmelser-vandkvalitet", "2026",
        "utility-level (Ringsted Vand), but the statement is about Ringsted as a whole"),
    one("Halsnæs", "medium",
        "Halsnæs groundwater report (April 2025): 'There are valid abstraction permits for about 2.1 million m3 of "
        "groundwater per year for waterworks alone, of which about 1.69 million m3/year is abstracted' (indvindings"
        "tilladelser på ca. 2,1 mio. m³ grundvand pr. år alene til vandværker); seven public water supplies.",
        "Halsnæs Kommune, Grundvandsredegørelse for Halsnæs Kommune (2025)",
        "https://kommuneplan.halsnaes.dk/media/2365/grundvandsredegoerelse-for-halsnaes-kommune_ver1.pdf", "2025"),
    one("Rebild", "medium",
        "Rebild Kommune: 'Clean groundwater is the foundation of the water supply' (Rent grundvand er fundamentet "
        "for vandforsyningen); most citizens are supplied by the 42 public waterworks.",
        "Rebild Kommune, Grundvand og drikkevand", "https://rebild.dk/borger/miljoe-klima-og-natur/grundvand-og-drikkevand",
        "2026"),
    one("Odsherred", "medium",
        "Odsherred Kommune, groundwater protection: 'The groundwater that is abstracted at the waterworks today has "
        "typically been more than 100 years on its way' (Det grundvand som indvindes på vandværkerne i dag).",
        "Odsherred Kommune, Grundvandsbeskyttelse",
        "https://www.odsherred.dk/da/bo-og-leve/affald-og-en-groen-hverdag/vand-og-strand/drikkevand/grundvandsbeskyttelse/",
        "2026", "the same page mentions 'groundwater boreholes or surface water' in a general sentence on waterworks; "
                "no surface-water works is named"),
    one("Faxe", "low",
        "Faxe Forsyning: 'Faxe Forsyning takes water from four groundwater boreholes' (Faxe Forsyning henter vand fra "
        "fire grundvandsboringer).",
        "Faxe Forsyning, Grundvandsboringer", "https://faxeforsyning.dk/faxe-vandforsyning-as/vandvaerker/grundvandsboringer",
        "2026", "utility-level (Faxe Forsyning, the one public waterworks; the municipality also has 17 private and 6 "
                "small waterworks, https://www.faxekommune.dk/da/borger/vandmiljoe/drikkevand)"),
    one("Norddjurs", "low",
        "Norddjurs water-supply plan 2024-2034, goals from the municipal plan 2021: 'The drinking-water supply shall "
        "be based on groundwater that has only undergone simple treatment' (Drikkevandsforsyningen skal baseres på "
        "grundvand); 'the groundwater in the deeper parts of the chalk ... is not suitable for drinking-water "
        "purposes'.",
        "Norddjurs Kommune, Vandforsyningsplan 2024-2034",
        "https://sektorplaner.norddjurs.dk/media/3454/vandforsyningsplan-2024-2034.pdf", "2024",
        "stated as a goal of the plan, not as a description of the present supply"),
    one("Stevns", "high",
        "Stevns groundwater protection plan 2025: 'Stevns Kommune's drinking-water resources come solely from "
        "abstraction of groundwater from the chalk aquifer' (Stevns Kommunes drikkevandsressourcer kommer udelukkende "
        "fra indvinding af grundvand fra kalkmagasinet).",
        "Stevns Kommune, Indsatsplan for grundvandsbeskyttelse (2025)",
        "https://cdn.stevns.dk/stevnskommune/Media/639068411916574618/Stevns_Indsatsplan_2025_11_13%20(1).pdf", "2025"),
    one("Solrød", "medium",
        "Solrød water-supply plan 2016-2026: 'The 5 waterworks in Solrød Kommune are responsible for the practical "
        "operation. They pump up groundwater, treat it if necessary, send it out to the consumers' (De pumper "
        "grundvand op).",
        "Solrød Kommune, Vandforsyningsplan 2016-2026",
        "https://cdn.solrod.dk/solroedkommune/Media/638650892762537961/vandforsyningsplan%202016%20-%202026.pdf", "2016"),
    one("Glostrup", "medium",
        "Glostrup water-supply plan 2013: 'Glostrup Kommune wants to keep the existing supply structure with supply "
        "of drinking water based on groundwater, where the water is delivered from the three waterworks in the "
        "municipality, Hovedvandværket, Hjælpevandværket and Ejby Vandværk, and from HOFOR' (forsyning af drikkevand "
        "baseret på grundvand).",
        "Glostrup Kommune, Vandforsyningsplan 2013", "https://adm.glostrup.dk/media/10165/vandforsyningsplan2013.pdf",
        "2013"),
    one("Lejre", "low",
        "Fors A/S annual responsibility report 2023: 'Fors A/S abstracts groundwater from well fields in Holbæk and "
        "Lejre kommuner. The groundwater is treated at our waterworks' (Fors A/S indvinder grundvand fra kildepladser "
        "i Holbæk og Lejre kommuner).",
        "Fors A/S, Ledelses- og ansvarlighedsrapport 2023", "https://www.fors.dk/media/y3xjw1wj/ledelses-og-ansvarlighedsrapport_wcag.pdf", "2023",
        "utility-level (Fors Vand Lejre is the municipality's public utility; private waterworks not covered)"),
    one("Holbæk", "low",
        "Fors A/S annual responsibility report 2023: 'Fors A/S abstracts groundwater from well fields in Holbæk and "
        "Lejre kommuner. The groundwater is treated at our waterworks' (Fors A/S indvinder grundvand fra kildepladser "
        "i Holbæk og Lejre kommuner).",
        "Fors A/S, Ledelses- og ansvarlighedsrapport 2023", "https://www.fors.dk/media/y3xjw1wj/ledelses-og-ansvarlighedsrapport_wcag.pdf", "2023",
        "utility-level (Fors Vand Holbæk); Holbæk also has about 42 consumer-owned waterworks "
        "(https://holbaek.dk/service-og-selvbetjening/teknik-og-miljoe/vand/drikkevand), not covered by this statement"),
    one("Lemvig", "high",
        "Lemvig Kommune: 'All water from the waterworks in Lemvig Kommune is groundwater, which is pumped up from the "
        "ground' (Alt vand fra vandværkerne i Lemvig Kommune er grundvand, som pumpes op af jorden).",
        "Lemvig Kommune, Grundvand og vandindvinding",
        "https://lemvig.dk/selvbetjening-og-service/natur-miljoe-og-klima/vand-og-spildevand/grundvand-og-vandindvinding",
        "2026"),
    one("Odder", "medium",
        "Odder water-supply plan 2016: the council wants 'a decentral drinking-water supply that continues to be "
        "based on clean groundwater' (en decentral drikkevandsforsyning, der fortsat er baseret på rent grundvand).",
        "Odder Kommune, Vandforsyningsplan 2016", "https://planportal.odder.dk/media/1988/vandforsyningsplan_maj2016.pdf",
        "2016"),
    one("Billund", "low",
        "Billund Vand & Energi: 'Our drinking water is pumped up from groundwater deposits protected by thick clay "
        "layers, which gives the drinking water in Billund Kommune a particularly good quality' (Vores drikkevand "
        "pumpes op fra grundvandsdepoter).",
        "Billund Vand & Energi, Værd at vide om drikkevand",
        "https://www.billundvand.dk/b%C3%A6redygtighed/v%C3%A6rd-at-vide-om-drikkevand/", "2026",
        "utility-level (Billund Vand & Energi); private waterworks not covered"),
    one("Kerteminde", "low",
        "Kerteminde Forsyning: 'Before the clean water comes out of your tap, the groundwater has been pumped up from "
        "the underground' (er grundvandet pumpet op fra under undergrunden); the boreholes take 'the aquifer we "
        "abstract the drinking water from'.",
        "Kerteminde Forsyning, Vandets vej fra undergrund til vandhane",
        "https://www.kertemindeforsyning.dk/vand/vandets-vej-fra-undergrund-til-drikkeglas", "2026",
        "utility-level (Kerteminde Forsyning, about 7,700 households); about 11 other public waterworks not covered"),
    dict(names=["Christiansø"], category="Desalinated seawater", confidence="high",
         evidence="Christiansø's own site: 'Up until a few years ago, the water supply was based solely on surface "
                  "water from the many water basins and dams on Frederiksø and Christiansø'; 'The drinking water "
                  "system has now been modernised and the water is a mix of desalinated water from the Baltic Sea "
                  "(approx. 80%) and water from wells on Christiansø (approx. 20%)'.",
         source_name="Christiansø (Ertholmene), Green Christiansø",
         source_url="https://www.christiansoe.dk/en/life-on-the-island/green-christiansoe/", year="2026",
         notes="share given (about 80% desalinated Baltic water); reverse-osmosis plant also described by Ingeniøren "
               "(https://ing.dk/artikel/tag-med-til-danmarks-yderste-skaer-her-plejer-de-oeens-diesel-hjerte-og-"
               "drikker-havvand, 2025)",
         water_body="Baltic Sea"),
    one("Læsø", "medium",
        "Læsø Kommune, dispensation on NVOC and colour: 'Læsø Vandværk has an abstraction permit of 312,500 m3/year "
        "and supplies water to about 2,650 consumers. The waterworks abstracts water from 21 boreholes on its well "
        "field at Højsande' (Vandværket indvinder vand fra 21 boringer); NVOC measures 'the groundwater's content' "
        "of organic matter. The groundwater protection plan names it 'the only waterworks on Læsø'.",
        "Læsø Kommune, 2. dispensation til NVOC og farvetal",
        "https://laesoe.dk/p/Dokumenter/Borger/Natur og miljø/Grundvand/NVOC og farvetal/2.-dispensation-til-NVOC-og-Farvetal.pdf",
        "undated"),
    one("Samsø", "medium",
        "Samsø water-supply plan 2024: 'there are now three waterworks that abstract from 12 boreholes in total. "
        "The abstraction takes place spread over the two areas on Samsø with special drinking-water interests (OSD)' "
        "(tre vandværker der indvinder fra tilsammen 12 boringer); the groundwater resource is 'primarily reserved "
        "for public water supply'.",
        "Samsø Kommune, Vandforsyningsplan 2024",
        "https://samsoe.dk/p/Regulativer Teknik og Miljoe/Vandforsyningsplan-2024_WT.pdf", "2024"),
    one("Ærø", "medium",
        "Groundwater protection plan for Ærø (Svendborg Kommune for Ærø Kommune, 2013): 'The aim of the plan is to "
        "ensure a long-term protection of the groundwater that is abstracted by the waterworks on Ærø' (det "
        "grundvand, der indvindes af vandværkerne på Ærø); four active waterworks.",
        "Ærø Kommune, Indsatsplan for grundvandsbeskyttelse på Ærø",
        "https://aeroekommune.dk/p/Vand og spildevand/Indsatsplan--1-.pdf", "2013"),
    one("Langeland", "medium",
        "Langeland water-supply plan 2025-2037: 'Rising sea level is not expected to affect the aquifers from which "
        "the waterworks abstract groundwater, since all aquifers lie deep' (de grundvandsmagasiner, som vandværkerne "
        "indvinder grundvand fra); 'On Langeland the groundwater resources are limited'.",
        "Langeland Kommune, Vandforsyningsplan 2025-2037",
        "https://langelandkommune.dk/p/Dokumenter/Borger/Bolig_og_byggeri/Vandforsyning/Vandforsyningplan-2025-2037.pdf",
        "2025"),
    one("Fanø", "medium",
        "Fanø Vand: 'The drinking water is made from groundwater found at about 40 metres depth on Fanø, in an area "
        "where the soil is not polluted' (Drikkevandet fremstilles af grundvand som findes i ca. 40 meters dybde på "
        "Fanø).",
        "Fanø Vand A/S, Om vand", "https://www.fanoevand.dk/om-vand/", "2026",
        "Fanø Vandværk is the only waterworks with its own boreholes on the island"),
    one("Brønderslev", "low",
        "Brønderslev Forsyning: 'A well field is a place where we take groundwater up from the underground at 50-75 "
        "metres depth to treat it at the waterworks before it is sent out to you as a consumer' (hvor vi henter "
        "grundvand op fra undergrunden i 50-75 meters dybde).",
        "Brønderslev Forsyning, Vand", "https://bronderslevforsyning.dk/vand", "2026",
        "utility-level (Brønderslev Forsyning); the municipality has 20 public waterworks, not all covered"),
    dict(names=["Ballerup", "Frederikssund"], category=GW, confidence="low",
         evidence="Novafos, 'Enough water for all in Ballerup, Egedal and Frederikssund': 'With a joint water supply "
                  "for Ballerup, Egedal and Frederikssund we can use the groundwater better' (kan vi udnytte "
                  "grundvandet bedre); 'From the new well fields the groundwater is taken to the waterworks, which "
                  "after treatment sends the drinking water out to the consumers'.",
         source_name="Novafos, Vand nok til alle i Ballerup, Egedal og Frederikssund",
         source_url="https://novafos.dk/drikkevand/vi-fremtidssikrer-vandforsyningen", year="2026",
         notes="utility-level (Novafos, the public utility of both municipalities); the page describes the planned "
               "joint supply (three new waterworks by 2030); Frederikssund also has 29 private public waterworks, "
               "not covered"),
]


def main():
    m = pd.read_csv(HERE / "municipalities.csv", dtype={"LAU_ID": str})
    by_name = dict(zip(m["LAU_NAME"], m["LAU_ID"]))
    rows = {}
    for s in STATEMENTS:
        for n in s["names"]:
            if n not in by_name:
                raise SystemExit(f"unknown LAU name: {n}")
            lau = by_name[n]
            if lau in rows:
                continue
            status = s.get("status", "found")
            rows[lau] = {"found_category": s["category"] if status == "found" else "",
                         "confidence": s["confidence"], "evidence": s["evidence"], "source_name": s["source_name"],
                         "source_url": s["source_url"], "year": s["year"], "status": status,
                         "notes": s["notes"], "water_body": s.get("water_body", "")}
    out = []
    for r in m.itertuples():
        base = {"country": "DK", "lau_id": r.LAU_ID, "municipality": r.LAU_NAME,
                "population": int(r.POP_2021) if pd.notna(r.POP_2021) else "", "current_category": "",
                "current_value_type": "", "water_body_lat": "", "water_body_lon": ""}
        base.update(rows.get(r.LAU_ID, {"found_category": "", "confidence": "", "evidence": "", "source_name": "",
                                        "source_url": "", "year": "", "status": "no source found",
                                        "notes": NOT_FOUND.get(r.LAU_NAME, "not searched (time box)"),
                                        "water_body": ""}))
        out.append(base)
    pd.DataFrame(out, columns=COLS).to_csv(OUT, index=False)
    d = pd.DataFrame(out)
    print(d["status"].value_counts().to_string())
    print(d.loc[d.status == "found", "found_category"].value_counts().to_string())
    print("found population share:", round(d.loc[d.status == "found", "population"].sum() / d["population"].sum(), 3))


# municipalities searched without a usable statement: name -> what was tried
NOT_FOUND = {
    "Frederikshavn": "searched 2026-12-29: frederikshavn.dk drinking-water pages and abstraction permits (single "
                     "waterworks only), Frederikshavn Forsyning's water page (no source kind stated); no statement "
                     "for the municipality",
    "Haderslev": "searched 2026-12-29: Vandforsyningsplan 2012-2022 status part (structure only), Provas pages (Dit "
                 "vand, nyt kildefelt; no source kind stated beyond boreholes being sampled)",
    "Skive": "searched 2026-12-29: skive.dk groundwater pages (permits, OSD), Skive Vand drinking-water page; no "
             "statement of the source kind",
    "Vejen": "searched 2026-12-29: vejen.dk water-supply page (404), Vejen Forsyning supply-area and news pages; no "
             "statement of the source kind",
    "Furesø": "searched 2026-12-29: furesoe.dk water-supply and abstraction pages, Furesø Vandforsyning home page; "
              "the 2016 water-supply plan link (furesoe.dn.dk) returned 404",
    "Jammerbugt": "searched 2026-12-29: jammerbugt.dk water-supply plan page (plan not opened in text form), "
                  "kommuneplan21 page unreachable",
    "Tønder": "searched 2026-12-29: toender.dk waterworks page (27 public waterworks 'with own abstraction', kind "
              "not stated), Tønder Forsyning water page",
    "Vesthimmerlands": "searched 2026-12-29: Vandforsyningsplan 2012-2022 bilag 7.1 (waterworks review, text not "
                       "readable), vesthimmerland.dk groundwater pages",
    "Nyborg": "searched 2026-12-29: kommuneplan2021.nyborg.dk water-abstraction page unreachable by script; "
              "nyborg.dk permits for single waterworks only",
    "Sorø": "searched 2026-12-29: Vandforsyningsplan 2021 web page (priorities and permits; no plain statement of "
            "the source kind found in the text read)",
    "Ishøj": "searched 2026-12-29: no Ishøj Kommune or Ishøj Forsyning page stating the source kind was found "
             "(job advertisements and Høje-Taastrup well-field documents only)",
    "Struer": "searched 2026-12-29: struer.dk drinking-water page (14 public waterworks, kind not stated), Venø "
              "groundwater mapping (one island only)",
    "Morsø": "searched 2026-12-29: Morsø Forsyning 'Øens vandværker' (28 waterworks, kind not stated), green council "
             "minutes 2024 (pesticides in waterworks)",
}

if __name__ == "__main__":
    main()
