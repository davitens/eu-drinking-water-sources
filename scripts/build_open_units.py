"""Open municipal boundaries for drawing the maps (the README map and Figs. 2 and 4 of the paper).

    python scripts/build_open_units.py

The dataset is keyed by the GISCO LAU 2021 codes, but the GISCO terms do not allow commercial reuse of the LAU
polygons, so the published maps are not drawn on them. They are drawn on the open boundary layers listed in SOURCES
(about one unit per municipality), and each open unit takes the value of the 1 km cells it covers on the
LAU-based grid (build_map.to_open_units). The LAU polygons are still used for the statistics and to carry the values
across, never drawn.

Output: data/raw/open_units/open_units.gpkg (CNTR_CODE as in the LAU table, source), not committed: it is rebuilt from
the sources here. The credits of every source are in data/LICENSE.
"""
import io
import json
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

import geopandas as gpd
import pandas as pd
from shapely.ops import polygonize, unary_union
from shapely.geometry import LineString, box

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "open_units"
OUT = RAW / "open_units.gpkg"
UA = "eu-drinking-water-sources/1.0 (https://github.com/davitens/eu-drinking-water-sources)"
GB_API = "https://www.geoboundaries.org/api/current/gbOpen/{iso3}/{level}/"
OVERPASS = "https://overpass-api.de/api/interpreter"
BKG = "https://daten.gdz.bkg.bund.de/produkte/vg/vg250_ebenen_0101/aktuell/vg250_01-01.utm32s.gpkg.ebenen.zip"
AT = ("https://www.statistik.gv.at/gs-open/GEODATA/ows?service=WFS&version=1.0.0&request=GetFeature"
      "&typeName=GEODATA:STATISTIK_AUSTRIA_GEM_20250101&outputFormat=SHAPE-ZIP&format_options=CHARSET:UTF-8")

# country (LAU code): (kind, layer, licence of that layer). geoBoundaries layers are the finest level whose licence
# is open without share-alike; OpenStreetMap (ODbL) is read directly where the finest geoBoundaries layer is CC BY-SA
SOURCES = {
    "AL": ("gb", "ALB/ADM3", "ODbL (OpenStreetMap)"),
    "AT": ("at", None, "CC BY 4.0 (Statistik Austria)"),
    "BA": ("gb", "BIH/ADM3", "public domain"),
    "BE": ("gb", "BEL/ADM4", "CC BY 4.0 (Statistics Belgium)"),
    "BG": ("gb", "BGR/ADM2", "public domain"),
    "CH": ("gb", "CHE/ADM3", "swisstopo open data"),
    "CY": ("osm", 8, "ODbL (OpenStreetMap)"),
    "CZ": ("gb", "CZE/ADM3", "ODbL (OpenStreetMap)"),
    "DE": ("bkg", None, "dl-de/by-2-0 (BKG VG250)"),
    "DK": ("gb", "DNK/ADM2", "public domain"),
    "EE": ("gb", "EST/ADM3", "ODbL (OpenStreetMap)"),
    "ES": ("gb", "ESP/ADM3", "CC BY 4.0 (IGN)"),
    "FI": ("gb", "FIN/ADM3", "ODbL (OpenStreetMap)"),
    "FR": ("gb", "FRA/ADM5", "Open Licence (Etalab)"),
    "UK": ("gb", "GBR/ADM3", "Open Government Licence v3.0 (ONS)"),
    "EL": ("gb", "GRC/ADM3", "CC0"),
    "HR": ("osm", 7, "ODbL (OpenStreetMap)"),
    "HU": ("gb", "HUN/ADM3", "ODbL (OpenStreetMap)"),
    "IE": ("gb", "IRL/ADM4", "CC BY 4.0 (Tailte Éireann)"),
    "IS": ("gb", "ISL/ADM2", "CC BY 4.0 (National Land Survey of Iceland)"),
    "IT": ("gb", "ITA/ADM4", "CC BY 3.0 (ISTAT)"),
    "LI": ("gb", "LIE/ADM1", "ODbL (OpenStreetMap)"),
    "LT": ("gb", "LTU/ADM3", "public domain"),
    "LU": ("gb", "LUX/ADM3", "public domain"),
    "LV": ("gb", "LVA/ADM2", "CC BY 4.0 (Valsts zemes dienests)"),
    "ME": ("gb", "MNE/ADM1", "ODbL (OpenStreetMap)"),
    "MK": ("osm", 7, "ODbL (OpenStreetMap)"),
    "MT": ("gb", "MLT/ADM1", "public domain"),
    "NL": ("gb", "NLD/ADM2", "CC0 (National Georegister)"),
    "NO": ("gb", "NOR/ADM2", "CC0"),
    "PL": ("osm", 7, "ODbL (OpenStreetMap)"),
    "PT": ("gb", "PRT/ADM3", "CC0 (DG Território)"),
    "RO": ("gb", "ROU/ADM2", "CC BY 4.0 (ANCPI)"),
    "RS": ("gb", "SRB/ADM2", "ODbL (OpenStreetMap)"),
    "SE": ("gb", "SWE/ADM3", "public domain (Lantmäteriet, Statistics Sweden)"),
    "SI": ("gb", "SVN/ADM2", "ODbL (OpenStreetMap)"),
    "SK": ("gb", "SVK/ADM4", "ODbL (OpenStreetMap)"),
    "XK": ("osm", 6, "ODbL (OpenStreetMap)"),
}
ISO2 = {"EL": "GR", "UK": "GB"}
# where the country's Natural Earth outline is narrower than its LAU units: the whole island of Cyprus (the LAU units
# cover the north too), as a box (lon0, lat0, lon1, lat1)
EXTENT = {"CY": (32.0, 34.4, 34.7, 35.8)}  # ISO 3166 codes where the LAU table writes another


def get(url, data=None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=900) as r:
        return r.read()


def cached(name, url):
    path = RAW / name
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(get(url))
    return path


def osm(iso2, level):
    """Administrative relations of one level from OpenStreetMap (Overpass API), as polygons: the outer ways
    polygonized, minus the inner ones. Relations of neighbouring countries that touch the area are dropped by their
    ISO3166-2 tag or, without one, by where their representative point lies."""
    path = RAW / f"osm_{iso2}_{level}.json"
    if not path.exists():
        q = (f'[out:json][timeout:900];rel["ISO3166-1"="{iso2}"][boundary=administrative];map_to_area->.a;'
             f"rel(area.a)[boundary=administrative][admin_level={level}];out geom;")
        RAW.mkdir(parents=True, exist_ok=True)
        path.write_bytes(get(OVERPASS, urllib.parse.urlencode({"data": q}).encode()))
    rows = []
    for e in json.loads(path.read_text())["elements"]:
        rings = {"outer": [], "inner": []}
        for m in e.get("members", []):
            if m["type"] == "way" and "geometry" in m and len(m["geometry"]) > 1:
                rings["inner" if m.get("role") == "inner" else "outer"].append(
                    LineString([(p["lon"], p["lat"]) for p in m["geometry"]]))
        outer = unary_union(list(polygonize(unary_union(rings["outer"])))) if rings["outer"] else None
        if outer is None or outer.is_empty:
            continue
        if rings["inner"]:
            outer = outer.difference(unary_union(list(polygonize(unary_union(rings["inner"])))))
        rows.append({"iso": e.get("tags", {}).get("ISO3166-2", ""), "geometry": outer})
    if not rows:
        raise SystemExit(f"no level-{level} relations from OpenStreetMap for {iso2}")
    g = gpd.GeoDataFrame(rows, geometry="geometry", crs=4326)
    return g, iso2


def main():
    ne = gpd.read_file(ROOT / "data" / "inputs" / "ne_admin1_europe.gpkg").dissolve("iso_a2")
    parts = []
    for cc, (kind, layer, _) in SOURCES.items():
        iso2 = ISO2.get(cc, cc)
        if kind == "gb":
            iso3, level = layer.split("/")
            path = RAW / f"gb_{iso3}_{level}.geojson"
            if not path.exists():
                meta = json.loads(get(GB_API.format(iso3=iso3, level=level)))
                cached(path.name, meta["simplifiedGeometryGeoJSON"])
            g = gpd.read_file(path)
        elif kind == "bkg":
            z = cached("vg250.zip", BKG)
            g = gpd.read_file(f"zip://{z}!vg250_ebenen_0101/DE_VG250.gpkg", layer="vg250_gem")
            g = g[g["GF"] == 4].to_crs(4326)
        elif kind == "at":
            g = gpd.read_file(f"zip://{cached('at_gem_20250101.zip', AT)}").to_crs(4326)
        else:
            g, _ = osm(iso2, layer)
            own = g["iso"].str.startswith(iso2 + "-")
            area = box(*EXTENT[cc]) if cc in EXTENT else ne.loc[iso2].geometry.buffer(0.02)
            inside = g.representative_point().within(area)
            g = g[own | ((g["iso"] == "") & inside)]
        g = g[["geometry"]].assign(CNTR_CODE=cc, source=SOURCES[cc][2])
        print(f"{cc}: {len(g)} units ({kind})")
        parts.append(g)
    units = gpd.GeoDataFrame(pd.concat(parts, ignore_index=True), geometry="geometry", crs=4326)
    units = units[units.geometry.notna() & ~units.geometry.is_empty].reset_index(drop=True)
    units["geometry"] = units.make_valid()
    units.to_file(OUT, driver="GPKG")
    print("open units:", len(units), "->", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
