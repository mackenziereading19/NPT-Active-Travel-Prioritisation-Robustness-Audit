from pathlib import Path
import csv
import re

ROOT = Path.home() / "Documents" / "NPT_Active_Travel_Prioritisation"

SRC = ROOT / "01_Source" / "raw" / "prioritised-routes-en.txt"
BASE = ROOT / "02_Data" / "canonical_route_evidence.csv"

OUT = (
    ROOT
    / "02_Data"
    / "canonical_route_evidence_repair_candidate.csv"
)

AUDIT = (
    ROOT
    / "04_QA"
    / "MULTILINE_FIELD_REPAIR_AUDIT.tsv"
)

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

impact_re = re.compile(
    r"(Very High Impact|High Impact|Medium Impact|Low Impact|Very Low Impact)"
    r"\s*$",
    re.I,
)

def norm(value):
    return re.sub(
        r"\s+",
        " ",
        value.strip(),
    )

def header_positions(raw):
    lower = raw.lower()

    labels = {
        "settlement":
            "settlement",
        "route_use":
            "route use",
        "description":
            "description",
    }

    result = {}

    for key, label in labels.items():
        pos = lower.find(label)

        if pos < 0:
            raise RuntimeError(
                f"HEADER_FIELD_NOT_FOUND={label}"
            )

        result[key] = pos

    return result

current_header = None
header_by_line = {}

for n, raw in enumerate(
    lines,
    start=1,
):
    if header_re.search(raw):
        current_header = header_positions(
            raw
        )

    header_by_line[n] = current_header

blocks = []
current = []

for n, raw in enumerate(
    lines,
    start=1,
):
    if raw.strip():
        current.append(
            (
                n,
                raw,
            )
        )
    else:
        if current:
            blocks.append(current)
            current = []

if current:
    blocks.append(current)

block_by_route = {}

for block in blocks:
    route_hits = []

    for n, raw in block:
        m = route_re.match(raw)

        if m:
            route_hits.append(
                (
                    n,
                    m.group(1).upper(),
                )
            )

    if not route_hits:
        continue

    if len(route_hits) != 1:
        raise SystemExit(
            "MULTIPLE_ROUTE_IDS_IN_BLOCK="
            + repr(route_hits)
        )

    line_no, route_id = route_hits[0]

    if route_id in block_by_route:
        raise SystemExit(
            f"DUPLICATE_ROUTE_BLOCK={route_id}"
        )

    block_by_route[route_id] = (
        line_no,
        block,
    )

if set(block_by_route) != set(baseline_by_id):
    missing = sorted(
        set(baseline_by_id)
        - set(block_by_route)
    )

    extra = sorted(
        set(block_by_route)
        - set(baseline_by_id)
    )

    raise SystemExit(
        f"BLOCK_ID_SET_MISMATCH "
        f"missing={missing} "
        f"extra={extra}"
    )

def reconstruct(route_id):
    route_line_no, block = (
        block_by_route[route_id]
    )

    pos = header_by_line.get(
        route_line_no
    )

    if pos is None:
        raise RuntimeError(
            f"NO_HEADER_FOR={route_id}"
        )

    settlement_start = pos[
        "settlement"
    ]

    route_use_start = pos[
        "route_use"
    ]

    description_start = pos[
        "description"
    ]

    settlement_parts = []
    description_parts = []

    for n, raw in block:
        padded = raw.ljust(
            max(
                len(raw),
                description_start + 1,
            )
        )

        settlement_piece = norm(
            padded[
                settlement_start:
                route_use_start
            ]
        )

        if settlement_piece:
            settlement_parts.append(
                settlement_piece
            )

        impact_match = (
            impact_re.search(raw)
        )

        if impact_match:
            desc_end = (
                impact_match.start()
            )
        else:
            desc_end = len(raw)

        if desc_end > description_start:
            description_piece = norm(
                raw[
                    description_start:
                    desc_end
                ]
            )

            if description_piece:
                description_parts.append(
                    description_piece
                )

    settlement = ""

    for piece in settlement_parts:
        if not settlement:
            settlement = piece
        elif settlement.endswith("-"):
            settlement += piece
        else:
            settlement += " " + piece

    settlement = norm(
        settlement
    )

    description = norm(
        " ".join(
            description_parts
        )
    )

    return {
        "settlement":
            settlement,
        "description":
            description,
        "block_start":
            block[0][0],
        "block_end":
            block[-1][0],
    }

candidate_rows = []
audit_rows = []

for old in baseline:
    rid = old["route_id"]

    new = dict(old)

    reconstructed = reconstruct(
        rid
    )

    if not old[
        "settlement"
    ].strip():
        new_value = reconstructed[
            "settlement"
        ]

        audit_rows.append({
            "route_id":
                rid,
            "field":
                "settlement",
            "old_value":
                old["settlement"],
            "new_value":
                new_value,
            "block_start":
                reconstructed[
                    "block_start"
                ],
            "block_end":
                reconstructed[
                    "block_end"
                ],
        })

        new[
            "settlement"
        ] = new_value

    if not old[
        "description"
    ].strip():
        new_value = reconstructed[
            "description"
        ]

        audit_rows.append({
            "route_id":
                rid,
            "field":
                "description",
            "old_value":
                old["description"],
            "new_value":
                new_value,
            "block_start":
                reconstructed[
                    "block_start"
                ],
            "block_end":
                reconstructed[
                    "block_end"
                ],
        })

        new[
            "description"
        ] = new_value

    candidate_rows.append(
        new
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
    writer.writerows(
        candidate_rows
    )

with AUDIT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=[
            "route_id",
            "field",
            "old_value",
            "new_value",
            "block_start",
            "block_end",
        ],
        delimiter="\t",
    )

    writer.writeheader()
    writer.writerows(
        audit_rows
    )

print(
    f"REPAIR_CELL_N={len(audit_rows)}"
)

print(
    "REPAIR_ROUTE_N="
    + str(
        len({
            row["route_id"]
            for row in audit_rows
        })
    )
)

print(
    "SETTLEMENT_REPAIR_N="
    + str(
        sum(
            row["field"]
            == "settlement"
            for row in audit_rows
        )
    )
)

print(
    "DESCRIPTION_REPAIR_N="
    + str(
        sum(
            row["field"]
            == "description"
            for row in audit_rows
        )
    )
)
