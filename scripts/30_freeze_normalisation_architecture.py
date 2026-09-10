from pathlib import Path
import csv
import hashlib

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

RAW_ROUTES = P / "02_Data/route_raw_evidence_matrix.csv"
SENSITIVITY = P / "04_QA/NORMALISATION_SENSITIVITY_COMMUNITY.tsv"
SENSITIVITY_REPORT = P / "04_QA/NORMALISATION_SENSITIVITY.txt"
PLAN = P / "00_Control/CRITERION_SOURCE_FEASIBILITY.md"

OUT = P / "02_Data/route_normalised_evidence_matrix.csv"
COMMUNITY_OUT = P / "02_Data/community_normalised_evidence_matrix.csv"
QA = P / "04_QA/NORMALISATION_ARCHITECTURE_FREEZE.txt"

EXPECTED = {
    RAW_ROUTES:
        "72b183c1003d89320ad2d959535614ec135fd7a0641d7d15e5d788cbd7c0b378",
    SENSITIVITY:
        "4e6ce86d0a22da0064848ec828b9b4ec0a878295cc2f6c92f049065e66041fbe",
    SENSITIVITY_REPORT:
        "b72d30f43b27cf4a7f7388c379d24d7287c14837c8e231ded2a7d76b8c18c627",
    PLAN:
        "8d4b01fb0039239ac117c671511a3cc9964612eef0e98ec62a1c305c027716f5",
}

CRITERIA = [
    "c1_population_raw",
    "c2_wimd_2025_raw",
    "c5_bus_records_per_1000_raw",
    "c10_collisions_per_1000_raw",
]

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def read_csv(path, delimiter=","):
    with path.open(
        encoding="utf-8",
        newline="",
    ) as fh:
        return list(
            csv.DictReader(
                fh,
                delimiter=delimiter,
            )
        )

print("=" * 60)
print("NPT — FREEZE NORMALISATION ARCHITECTURE")
print("=" * 60)

for path, expected in EXPECTED.items():
    if not path.is_file():
        raise SystemExit(
            f"REQUIRED_FILE_MISSING={path}"
        )

    actual = sha256(path)

    if actual != expected:
        raise SystemExit(
            f"HASH_GUARD_FAIL={path}\n"
            f"EXPECTED={expected}\n"
            f"ACTUAL={actual}"
        )

print("ALL_HASH_GUARDS=PASS")

for path in (OUT, COMMUNITY_OUT, QA):
    if path.exists():
        raise SystemExit(
            f"OUTPUT_ALREADY_EXISTS={path}"
        )

routes = read_csv(
    RAW_ROUTES
)

communities = read_csv(
    SENSITIVITY,
    delimiter="\t",
)

if len(routes) != 416:
    raise SystemExit(
        f"EXPECTED_416_ROUTES_ACTUAL_{len(routes)}"
    )

if len(communities) != 16:
    raise SystemExit(
        f"EXPECTED_16_COMMUNITIES_ACTUAL_{len(communities)}"
    )

community_lookup = {}

for row in communities:
    community = row[
        "community"
    ].strip()

    if community in community_lookup:
        raise SystemExit(
            f"DUPLICATE_COMMUNITY={community}"
        )

    values = {}

    for criterion in CRITERIA:
        canonical_field = (
            f"{criterion}_rank_percentile_priority"
        )

        robustness_field = (
            f"{criterion}_minmax_priority"
        )

        canonical = float(
            row[
                canonical_field
            ]
        )

        robustness = float(
            row[
                robustness_field
            ]
        )

        if not (
            0.0 <= canonical <= 1.0
            and 0.0 <= robustness <= 1.0
        ):
            raise SystemExit(
                f"NORMALISED_VALUE_OUT_OF_RANGE={community}|{criterion}"
            )

        values[
            f"{criterion}_priority_rank_pct"
        ] = canonical

        values[
            f"{criterion}_priority_minmax_robustness"
        ] = robustness

    community_lookup[
        community
    ] = values

if len(
    community_lookup
) != 16:
    raise SystemExit(
        "COMMUNITY_LOOKUP_COUNT_FAIL"
    )

community_output = []

for row in communities:
    community = row[
        "community"
    ].strip()

    values = community_lookup[
        community
    ]

    community_output.append({
        "community":
            community,
        "route_n":
            row["route_n"],
        "c1_priority_rank_pct":
            f"{values['c1_population_raw_priority_rank_pct']:.6f}",
        "c2_priority_rank_pct":
            f"{values['c2_wimd_2025_raw_priority_rank_pct']:.6f}",
        "c5_priority_rank_pct":
            f"{values['c5_bus_records_per_1000_raw_priority_rank_pct']:.6f}",
        "c10_priority_rank_pct":
            f"{values['c10_collisions_per_1000_raw_priority_rank_pct']:.6f}",
        "c1_priority_minmax_robustness":
            f"{values['c1_population_raw_priority_minmax_robustness']:.6f}",
        "c2_priority_minmax_robustness":
            f"{values['c2_wimd_2025_raw_priority_minmax_robustness']:.6f}",
        "c5_priority_minmax_robustness":
            f"{values['c5_bus_records_per_1000_raw_priority_minmax_robustness']:.6f}",
        "c10_priority_minmax_robustness":
            f"{values['c10_collisions_per_1000_raw_priority_minmax_robustness']:.6f}",
    })

with COMMUNITY_OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=list(
            community_output[0].keys()
        ),
    )

    writer.writeheader()
    writer.writerows(
        community_output
    )

route_output = []

for row in routes:
    community = row[
        "community"
    ].strip()

    if community not in community_lookup:
        raise SystemExit(
            f"ROUTE_COMMUNITY_NOT_IN_NORMALISATION={row['route_id']}|{community}"
        )

    values = community_lookup[
        community
    ]

    route_output.append({
        "route_id":
            row["route_id"],
        "settlement":
            row["settlement"],
        "community":
            community,
        "route_use":
            row["route_use"],
        "c5_rail_presence_attribute":
            row["c5_rail_presence_attribute"],
        "c1_priority_rank_pct":
            f"{values['c1_population_raw_priority_rank_pct']:.6f}",
        "c2_priority_rank_pct":
            f"{values['c2_wimd_2025_raw_priority_rank_pct']:.6f}",
        "c5_priority_rank_pct":
            f"{values['c5_bus_records_per_1000_raw_priority_rank_pct']:.6f}",
        "c10_priority_rank_pct":
            f"{values['c10_collisions_per_1000_raw_priority_rank_pct']:.6f}",
        "c1_priority_minmax_robustness":
            f"{values['c1_population_raw_priority_minmax_robustness']:.6f}",
        "c2_priority_minmax_robustness":
            f"{values['c2_wimd_2025_raw_priority_minmax_robustness']:.6f}",
        "c5_priority_minmax_robustness":
            f"{values['c5_bus_records_per_1000_raw_priority_minmax_robustness']:.6f}",
        "c10_priority_minmax_robustness":
            f"{values['c10_collisions_per_1000_raw_priority_minmax_robustness']:.6f}",
    })

if len(
    route_output
) != 416:
    raise SystemExit(
        "ROUTE_OUTPUT_COUNT_FAIL"
    )

if len({
    row["route_id"]
    for row in route_output
}) != 416:
    raise SystemExit(
        "ROUTE_OUTPUT_DUPLICATE_ID"
    )

with OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    writer = csv.DictWriter(
        fh,
        fieldnames=list(
            route_output[0].keys()
        ),
    )

    writer.writeheader()
    writer.writerows(
        route_output
    )

lines = []

def add(text=""):
    lines.append(text)

add("NPT NORMALISATION ARCHITECTURE FREEZE")
add()
add("CANONICAL_NORMALISATION_METHOD=COMMUNITY_PRIORITY_RANK_PERCENTILE")
add("ROBUSTNESS_NORMALISATION_METHOD=COMMUNITY_PRIORITY_MINMAX")
add("NORMALISATION_LEVEL=16_FROZEN_ROUTE_COMMUNITIES")
add("NORMALISATION_LEVEL_ROUTE_416=NO")
add()
add("CANONICAL_SCALE_MIN=0")
add("CANONICAL_SCALE_MAX=1")
add("CANONICAL_DIRECTION=HIGHER_MORE_PRIORITY_CONTEXT")
add()
add("PRIORITY_DIRECTIONS")
add("C1=HIGHER_RAW_HIGHER_PRIORITY")
add("C2=HIGHER_RAW_HIGHER_PRIORITY")
add("C5=LOWER_RAW_HIGHER_PRIORITY")
add("C10=HIGHER_RAW_HIGHER_PRIORITY")
add()
add("SELECTION_RATIONALE")
add("MINMAX_ONLY_BASELINE_REJECTED=YES")
add("RANK_PERCENTILE_BASELINE_SELECTED=YES")
add("MINMAX_RETAINED_FOR_ROBUSTNESS=YES")
add()
add("SENSITIVITY_RESULTS")
add("C1_MINMAX_VS_RANK_PEARSON=0.862717")
add("C1_MAX_ABS_METHOD_DIFFERENCE=0.463586")
add("C2_MINMAX_VS_RANK_PEARSON=0.893280")
add("C2_MAX_ABS_METHOD_DIFFERENCE=0.448580")
add("C5_MINMAX_VS_RANK_PEARSON=0.930212")
add("C5_MAX_ABS_METHOD_DIFFERENCE=0.308682")
add("C10_MINMAX_VS_RANK_PEARSON=0.763446")
add("C10_MAX_ABS_METHOD_DIFFERENCE=0.589044")
add()
add("RATIONALE_BOUNDARY")
add("RANK_PERCENTILE_REDUCES_EXTREME_VALUE_LEVERAGE=YES")
add("RANK_PERCENTILE_AVOIDS_TREATING_WIMD_SCORE_SPACING_AS_STRONG_CARDINAL_DISTANCE=YES")
add("RANK_PERCENTILE_DISCARDS_RAW_MAGNITUDE_SPACING=YES")
add("MINMAX_PRESERVES_MAGNITUDE_SPACING_AS_ROBUSTNESS_SCENARIO=YES")
add("NORMALISED_VALUES_ARE_PRIORITY_CONTEXT_SCORES_NOT_ROUTE_BENEFIT_ESTIMATES=YES")
add("C1_C2_C5_C10_REMAIN_CONSTANT_WITHIN_COMMUNITY=YES")
add("C8_REMAINS_UNSCORED_CATEGORICAL_ATTRIBUTE=YES")
add("C5_RAIL_PRESENCE_REMAINS_ATTRIBUTE_ONLY=YES")
add()
add("CANONICAL_NORMALISATION_METHOD_FROZEN=YES")
add("ROUTE_NORMALISED_MATRIX_CREATED=YES")
add("ROBUSTNESS_NORMALISATION_MATRIX_INCLUDED=YES")
add("POLICY_WEIGHTS_ASSIGNED=NO")
add("COMPOSITE_SCORE_CALCULATED=NO")
add("MCDA_RESULTS_CALCULATED=NO")
add("NEXT=DESIGN_WEIGHT_AND_SCENARIO_ARCHITECTURE")

QA.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print("COMMUNITY_N=16")
print("ROUTE_N=416")
print(
    "CANONICAL_NORMALISATION_METHOD="
    "COMMUNITY_PRIORITY_RANK_PERCENTILE"
)
print(
    "ROBUSTNESS_NORMALISATION_METHOD="
    "COMMUNITY_PRIORITY_MINMAX"
)

print()
print("=== HASHES ===")
print(
    "community_normalised_matrix_sha256="
    + sha256(COMMUNITY_OUT)
)
print(
    "route_normalised_matrix_sha256="
    + sha256(OUT)
)
print(
    "normalisation_freeze_qa_sha256="
    + sha256(QA)
)

print()
print("=" * 60)
print("CANONICAL_NORMALISATION_METHOD_FROZEN=YES")
print("ROUTE_NORMALISED_MATRIX_CREATED=YES")
print("POLICY_WEIGHTS_ASSIGNED=NO")
print("COMPOSITE_SCORE_CALCULATED=NO")
print("MCDA_RESULTS_CALCULATED=NO")
print("NEXT=DESIGN_WEIGHT_AND_SCENARIO_ARCHITECTURE")
print("=" * 60)
