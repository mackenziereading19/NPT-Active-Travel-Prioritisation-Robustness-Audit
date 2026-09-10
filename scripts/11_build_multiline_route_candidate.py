from pathlib import Path
import csv
import re

ROOT = Path.home() / "Documents" / "NPT_Active_Travel_Prioritisation"

SRC = ROOT / "01_Source" / "raw" / "prioritised-routes-en.txt"
BASE = ROOT / "02_Data" / "canonical_route_evidence.csv"
OUT = ROOT / "02_Data" / "canonical_route_evidence_multiline_candidate.csv"
DIFF = ROOT / "04_QA" / "MULTILINE_PARSER_DIFF.tsv"

lines = SRC.read_text(
    encoding="utf-8",
    errors="replace",
).splitlines()

with BASE.open(
    encoding="utf-8",
    newline="",
) as fh:
    baseline = list(csv.DictReader(fh))

baseline_by_id = {
    row["route_id"]: row
    for row in baseline
}

route_re = re.compile(
    r"^\s*((?:FR|NPT)-[A-Z0-9]+-(?:SU|W|C)[A-Z0-9-]*)\b",
    re.I,
)

header_re = re.compile(
    r"ATNM ID\s+Settlement\s+Route Use\s+Description\s+Impact",
    re.I,
)

impact_map = {
    "very high impact": ("VERY_HIGH", 5),
    "high impact": ("HIGH", 4),
    "medium impact": ("MEDIUM", 3),
    "low impact": ("LOW", 2),
    "very low impact": ("VERY_LOW", 1),
}

def norm(value):
    return re.sub(
        r"\s+",
        " ",
        value.strip(),
    )

def find_header_positions(line):
    labels = [
        "ATNM ID",
        "Settlement",
        "Route Use",
        "Description",
        "Impact",
    ]

    positions = []

    lower = line.lower()

    for label in labels:
        pos = lower.find(
            label.lower()
        )

        if pos < 0:
            raise ValueError(
                f"Header label missing: {label!r}"
            )

        positions.append(pos)

    return positions

current_header = None
header_for_line = {}

for n, line in enumerate(
    lines,
    start=1,
):
    if header_re.search(line):
        current_header = find_header_positions(line)

    header_for_line[n] = current_header

blocks = []
current = []

for n, raw in enumerate(
    lines,
    start=1,
):
    if raw.strip():
        current.append((n, raw))
    else:
        if current:
            blocks.append(current)
            current = []

if current:
    blocks.append(current)

parsed = {}

for block in blocks:
    route_entries = []

    for n, raw in block:
        m = route_re.match(raw)

        if m:
            route_entries.append(
                (
                    n,
                    raw,
                    m.group(1).upper(),
                )
            )

    if not route_entries:
        continue

    if len(route_entries) != 1:
        raise SystemExit(
            "MULTIPLE_ROUTE_IDS_IN_BLOCK="
            + repr(route_entries)
        )

    route_line_no, route_line, route_id = route_entries[0]

    if route_id in parsed:
        raise SystemExit(
            f"DUPLICATE_PARSED_ROUTE={route_id}"
        )

    positions = header_for_line.get(
        route_line_no
    )

    if positions is None:
        raise SystemExit(
            f"NO_HEADER_FOR_ROUTE={route_id}"
        )

    id_start, settlement_start, use_start, desc_start, impact_start = positions

    settlement_parts = []
    use_parts = []
    description_parts = []
    impact_parts = []

    for n, raw in block:
        padded = raw.ljust(
            impact_start + 100
        )

        settlement_piece = norm(
            padded[
                settlement_start:
                use_start
            ]
        )

        use_piece = norm(
            padded[
                use_start:
                desc_start
            ]
        )

        description_piece = norm(
            padded[
                desc_start:
                impact_start
            ]
        )

        impact_piece = norm(
            padded[
                impact_start:
            ]
        )

        if settlement_piece:
            settlement_parts.append(
                settlement_piece
            )

        if use_piece:
            use_parts.append(
                use_piece
            )

        if description_piece:
            description_parts.append(
                description_piece
            )

        if impact_piece:
            impact_parts.append(
                impact_piece
            )

    settlement = norm(
        " ".join(settlement_parts)
    )

    route_use = norm(
        " ".join(use_parts)
    )

    description = norm(
        " ".join(description_parts)
    )

    impact_text = norm(
        " ".join(impact_parts)
    )

    impact_key = impact_text.lower()

    if impact_key not in impact_map:
        raise SystemExit(
            f"UNEXPECTED_IMPACT={route_id}:{impact_text!r}"
        )

    impact_class, impact_ordinal = impact_map[
        impact_key
    ]

    parsed[route_id] = {
        "route_id": route_id,
        "settlement": settlement,
        "route_use": route_use,
        "description": description,
        "impact_class": impact_class,
        "impact_ordinal": str(impact_ordinal),
        "source_block_start": str(block[0][0]),
        "source_block_end": str(block[-1][0]),
    }

if len(parsed) != 416:
    raise SystemExit(
        f"EXPECTED_416_PARSED_ACTUAL_{len(parsed)}"
    )

if set(parsed) != set(baseline_by_id):
    missing = sorted(
        set(baseline_by_id) - set(parsed)
    )

    extra = sorted(
        set(parsed) - set(baseline_by_id)
    )

    raise SystemExit(
        f"ID_SET_MISMATCH missing={missing} extra={extra}"
    )

candidate_rows = []
diff_rows = []

for old in baseline:
    rid = old["route_id"]
    new = parsed[rid]

    candidate = {
        "published_order":
            old["published_order"],
        "route_id":
            rid,
        "section":
            old["section"],
        "settlement":
            new["settlement"],
        "route_use":
            new["route_use"],
        "description":
            new["description"],
        "impact_class":
            new["impact_class"],
        "impact_ordinal":
            new["impact_ordinal"],
    }

    candidate_rows.append(candidate)

    for field in [
        "settlement",
        "route_use",
        "description",
        "impact_class",
        "impact_ordinal",
    ]:
        if old[field] != candidate[field]:
            diff_rows.append({
                "published_order":
                    old["published_order"],
                "route_id":
                    rid,
                "field":
                    field,
                "old_value":
                    old[field],
                "new_value":
                    candidate[field],
                "source_block_start":
                    new["source_block_start"],
                "source_block_end":
                    new["source_block_end"],
            })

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
    writer.writerows(candidate_rows)

with DIFF.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=[
            "published_order",
            "route_id",
            "field",
            "old_value",
            "new_value",
            "source_block_start",
            "source_block_end",
        ],
        delimiter="\t",
    )

    writer.writeheader()
    writer.writerows(diff_rows)

print("MULTILINE_PARSE_COMPLETE=YES")
print(f"PARSED_ROUTE_N={len(parsed)}")
print(f"DIFF_CELL_N={len(diff_rows)}")
print(
    "DIFF_ROUTE_N="
    + str(
        len({
            row["route_id"]
            for row in diff_rows
        })
    )
)

for field in [
    "settlement",
    "route_use",
    "description",
    "impact_class",
    "impact_ordinal",
]:
    print(
        f"DIFF_{field.upper()}_N="
        + str(
            sum(
                row["field"] == field
                for row in diff_rows
            )
        )
    )
