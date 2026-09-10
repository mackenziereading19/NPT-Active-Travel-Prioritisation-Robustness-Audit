from pathlib import Path
import csv
import re

ROOT = Path.home() / "Documents" / "NPT_Active_Travel_Prioritisation"
SRC = ROOT / "01_Source" / "raw" / "prioritised-routes-en.txt"
OUT = ROOT / "02_Data" / "canonical_route_evidence.csv"

text = SRC.read_text(
    encoding="utf-8",
    errors="replace",
)

route_re = re.compile(
    r"^(FR-[A-Z0-9]+-(?:SU|W|C)[A-Z0-9-]*|NPT-[A-Z0-9]+-(?:SU|W|C)[A-Z0-9-]*)"
    r"\s+"
    r"(.*?)"
    r"\s+"
    r"(Very High Impact|High Impact|Medium Impact|Low Impact|Very Low Impact)"
    r"\s*$",
    re.I,
)

section = None
rows = []

for raw_line in text.splitlines():
    line = re.sub(
        r"\s+",
        " ",
        raw_line.strip(),
    )

    if re.search(
        r"Section 1",
        line,
        re.I,
    ):
        section = "HIGH_PRIORITY_SECTION"
        continue

    if re.search(
        r"Section 2",
        line,
        re.I,
    ):
        section = "MEDIUM_PRIORITY_SECTION"
        continue

    if re.search(
        r"Section 3",
        line,
        re.I,
    ):
        section = "LOW_PRIORITY_SECTION"
        continue

    m = route_re.match(line)

    if not m:
        continue

    route_id = m.group(1).upper()
    middle = m.group(2).strip()
    impact = m.group(3).title()

    if impact == "Very High Impact":
        impact_class = "VERY_HIGH"
        impact_ordinal = 5
    elif impact == "High Impact":
        impact_class = "HIGH"
        impact_ordinal = 4
    elif impact == "Medium Impact":
        impact_class = "MEDIUM"
        impact_ordinal = 3
    elif impact == "Low Impact":
        impact_class = "LOW"
        impact_ordinal = 2
    elif impact == "Very Low Impact":
        impact_class = "VERY_LOW"
        impact_ordinal = 1
    else:
        raise RuntimeError(
            f"Unexpected impact: {impact}"
        )

    route_use = None

    for candidate in [
        "Walking and Cycling",
        "Cycling",
        "Walking",
    ]:
        if candidate.lower() in middle.lower():
            route_use = candidate
            break

    settlement = ""
    description = middle

    if route_use:
        parts = re.split(
            re.escape(route_use),
            middle,
            maxsplit=1,
            flags=re.I,
        )

        settlement = parts[0].strip()
        description = parts[1].strip()

    rows.append({
        "published_order": len(rows) + 1,
        "route_id": route_id,
        "section": section or "",
        "settlement": settlement,
        "route_use": route_use or "",
        "description": description,
        "impact_class": impact_class,
        "impact_ordinal": impact_ordinal,
    })

seen = set()
duplicates = []

for row in rows:
    rid = row["route_id"]

    if rid in seen:
        duplicates.append(rid)

    seen.add(rid)

if duplicates:
    raise SystemExit(
        "DUPLICATE_ROUTE_IDS="
        + ",".join(sorted(set(duplicates)))
    )

with OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=[
            "published_order",
            "route_id",
            "section",
            "settlement",
            "route_use",
            "description",
            "impact_class",
            "impact_ordinal",
        ],
    )

    writer.writeheader()
    writer.writerows(rows)

print(f"ROUTE_ROWS={len(rows)}")
print(
    f"UNIQUE_ROUTE_IDS={len(seen)}"
)

from collections import Counter

counts = Counter(
    row["impact_class"]
    for row in rows
)

for key in [
    "VERY_HIGH",
    "HIGH",
    "MEDIUM",
    "LOW",
    "VERY_LOW",
]:
    print(
        f"{key}_N={counts.get(key, 0)}"
    )
