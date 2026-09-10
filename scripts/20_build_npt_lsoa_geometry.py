from pathlib import Path
from collections import defaultdict
import csv
import json
import sys

from osgeo import ogr, osr, gdal

gdal.UseExceptions()

ROOT = Path.home() / "Documents" / "NPT_Active_Travel_Prioritisation"

SRC = (
    ROOT
    / "01_Source"
    / "C2_Geography_Discovery"
    / "lsoa_2021_w_hwm.geojson"
)

WIMD = (
    ROOT
    / "02_Data"
    / "C2_WIMD_2025"
    / "npt_wimd_2025_rank_score_join.csv"
)

OUT = (
    ROOT
    / "02_Data"
    / "C2_WIMD_2025"
    / "npt_lsoa_2021_dissolved.geojson"
)

with WIMD.open(
    encoding="utf-8",
    newline="",
) as fh:
    rows = list(csv.DictReader(fh))

npt_codes = {
    row["LSOA code"].strip()
    for row in rows
}

assert len(npt_codes) == 90

ds = ogr.Open(str(SRC))

if ds is None:
    raise SystemExit("SOURCE_OPEN_FAIL")

layer = ds.GetLayer(0)

grouped = defaultdict(list)
names = defaultdict(set)

for feature in layer:
    code = str(
        feature.GetField("lsoa21cd")
        or ""
    ).strip()

    if code not in npt_codes:
        continue

    name = str(
        feature.GetField("lsoa21nm")
        or ""
    ).strip()

    geom = feature.GetGeometryRef()

    if geom is None:
        raise SystemExit(
            f"MISSING_GEOMETRY={code}"
        )

    grouped[code].append(
        geom.Clone()
    )

    names[code].add(name)

ds = None

if set(grouped) != npt_codes:
    missing = sorted(
        npt_codes - set(grouped)
    )

    raise SystemExit(
        f"NPT_CODE_COVERAGE_FAIL={missing}"
    )

def dissolve(parts):
    result = parts[0].Clone()

    for geom in parts[1:]:
        result = result.Union(
            geom
        )

        if result is None:
            raise RuntimeError(
                "UNION_RETURNED_NONE"
            )

    return result

features = []

for code in sorted(grouped):
    if len(names[code]) != 1:
        raise SystemExit(
            f"NAME_CONFLICT={code}:{sorted(names[code])}"
        )

    geom = dissolve(
        grouped[code]
    )

    if not geom.IsValid():
        raise SystemExit(
            f"INVALID_DISSOLVED_GEOMETRY={code}"
        )

    geom_json = json.loads(
        geom.ExportToJson()
    )

    features.append({
        "type": "Feature",
        "properties": {
            "lsoa21cd":
                code,
            "lsoa21nm":
                next(
                    iter(names[code])
                ),
            "source_part_n":
                len(grouped[code]),
        },
        "geometry":
            geom_json,
    })

assert len(features) == 90
assert len({
    f["properties"]["lsoa21cd"]
    for f in features
}) == 90

collection = {
    "type":
        "FeatureCollection",
    "name":
        "npt_lsoa_2021_dissolved",
    "crs": {
        "type":
            "name",
        "properties": {
            "name":
                "urn:ogc:def:crs:EPSG::27700"
        },
    },
    "features":
        features,
}

OUT.write_text(
    json.dumps(
        collection,
        ensure_ascii=False,
        separators=(",", ":"),
    )
    + "\n",
    encoding="utf-8",
)

print(
    f"OUTPUT_FEATURE_N={len(features)}"
)

print(
    "OUTPUT_UNIQUE_CODE_N="
    + str(
        len({
            f["properties"]["lsoa21cd"]
            for f in features
        })
    )
)

multipart_source = [
    f
    for f in features
    if f["properties"][
        "source_part_n"
    ] > 1
]

print(
    f"MULTIPART_SOURCE_CODE_N={len(multipart_source)}"
)

for feature in multipart_source:
    p = feature["properties"]

    print(
        f"MULTIPART_SOURCE={p['lsoa21cd']}"
        f"\tparts={p['source_part_n']}"
        f"\tname={p['lsoa21nm']}"
    )
