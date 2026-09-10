from pathlib import Path
from collections import Counter, defaultdict
import csv
import hashlib
import math

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

ROUTES = P / "02_Data/route_normalised_evidence_matrix.csv"
COMMUNITY_SCORES = P / "02_Data/community_scenario_scores.csv"
MINMAX = P / "02_Data/community_scenario_scores_minmax_robustness.csv"
NORMALISATION_COMPARE = P / "04_QA/NORMALISATION_SCENARIO_RANK_COMPARISON.tsv"

ROUTE_OUT = P / "02_Data/route_scenario_context_scores.csv"
TIES_OUT = P / "04_QA/ROUTE_TIE_STRUCTURE.tsv"
REPORT = P / "04_QA/ROUTE_TIE_STRUCTURE.txt"

EXPECTED = {
    ROUTES:
        "9fc54b7e25e2e1f1f252913042a3985bac5a4a2d7ddd8715e6cd44e9701a948d",
    COMMUNITY_SCORES:
        "3092e047b4b90506a135a1dc2ac903138d8f7924200b6edc812e595059c6ba09",
    MINMAX:
        "2e95418870dc4966a551814a3d17e9395cc2016a9e69f9d9274dc4e4d0f33e81",
    NORMALISATION_COMPARE:
        "057dbe88c58b950e49459c8ad0fd203c6b6e91fcc796576c9412e7bf0bed10f7",
}

SCENARIOS = [
    "S0_BALANCED",
    "S1_POPULATION_EMPHASIS",
    "S2_EQUITY_EMPHASIS",
    "S3_PT_DEFICIT_EMPHASIS",
    "S4_SAFETY_EMPHASIS",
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
print("NPT — ROUTE TIE STRUCTURE")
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

for path in (
    ROUTE_OUT,
    TIES_OUT,
    REPORT,
):
    if path.exists():
        raise SystemExit(
            f"OUTPUT_ALREADY_EXISTS={path}"
        )

routes = read_csv(
    ROUTES
)

communities = read_csv(
    COMMUNITY_SCORES
)

if len(routes) != 416:
    raise SystemExit(
        f"EXPECTED_416_ROUTES_ACTUAL_{len(routes)}"
    )

if len(communities) != 16:
    raise SystemExit(
        f"EXPECTED_16_COMMUNITIES_ACTUAL_{len(communities)}"
    )

community_lookup = {
    row["community"]: row
    for row in communities
}

if len(community_lookup) != 16:
    raise SystemExit(
        "COMMUNITY_SCORE_DUPLICATE"
    )

route_output = []

for row in routes:
    community = row[
        "community"
    ].strip()

    if community not in community_lookup:
        raise SystemExit(
            f"ROUTE_COMMUNITY_SCORE_MISSING="
            f"{row['route_id']}|{community}"
        )

    scores = community_lookup[
        community
    ]

    out = {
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
    }

    for sid in SCENARIOS:
        out[
            f"{sid}_context_score"
        ] = scores[
            f"{sid}_score"
        ]

        out[
            f"{sid}_community_rank"
        ] = scores[
            f"{sid}_rank"
        ]

    route_output.append(
        out
    )

if len(route_output) != 416:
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

with ROUTE_OUT.open(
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

community_route_counts = Counter(
    row["community"]
    for row in route_output
)

tie_rows = []

for community, route_n in sorted(
    community_route_counts.items(),
    key=lambda x: (
        -x[1],
        x[0],
    ),
):
    source = community_lookup[
        community
    ]

    row = {
        "community":
            community,
        "route_n":
            route_n,
        "route_share":
            route_n / 416.0,
    }

    for sid in SCENARIOS:
        row[
            f"{sid}_score"
        ] = float(
            source[
                f"{sid}_score"
            ]
        )

        row[
            f"{sid}_rank"
        ] = float(
            source[
                f"{sid}_rank"
            ]
        )

    tie_rows.append(
        row
    )

with TIES_OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    fields = list(
        tie_rows[0].keys()
    )

    writer = csv.DictWriter(
        fh,
        fieldnames=fields,
        delimiter="\t",
    )

    writer.writeheader()

    for row in tie_rows:
        out = dict(row)

        out[
            "route_share"
        ] = (
            f"{row['route_share']:.6f}"
        )

        for sid in SCENARIOS:
            out[
                f"{sid}_score"
            ] = (
                f"{row[f'{sid}_score']:.6f}"
            )

            out[
                f"{sid}_rank"
            ] = (
                f"{row[f'{sid}_rank']:.1f}"
            )

        writer.writerow(
            out
        )

single_route_communities = [
    row["community"]
    for row in tie_rows
    if row["route_n"] == 1
]

multi_route_communities = [
    row
    for row in tie_rows
    if row["route_n"] > 1
]

routes_in_multi_route_ties = sum(
    row["route_n"]
    for row in multi_route_communities
)

largest_tie = max(
    tie_rows,
    key=lambda row:
        row["route_n"],
)

scenario_rank_group_counts = {}

for sid in SCENARIOS:
    groups = defaultdict(list)

    for row in tie_rows:
        rank = row[
            f"{sid}_rank"
        ]

        groups[
            rank
        ].append(
            row["community"]
        )

    scenario_rank_group_counts[
        sid
    ] = groups

print()
print(
    "=== COMMUNITY TIE GROUPS ==="
)

for row in tie_rows:
    print(
        f"{row['community']}"
        f"\troutes={row['route_n']}"
        f"\tshare={row['route_share']:.6f}"
    )

print()
print(
    "=== STRUCTURAL SUMMARY ==="
)

print(
    f"COMMUNITY_N={len(tie_rows)}"
)

print(
    f"SINGLE_ROUTE_COMMUNITY_N={len(single_route_communities)}"
)

print(
    f"MULTI_ROUTE_COMMUNITY_N={len(multi_route_communities)}"
)

print(
    f"ROUTES_IN_MULTI_ROUTE_CONTEXT_TIES="
    f"{routes_in_multi_route_ties}"
)

print(
    f"ROUTES_IN_MULTI_ROUTE_CONTEXT_TIES_SHARE="
    f"{routes_in_multi_route_ties / 416.0:.6f}"
)

print(
    f"LARGEST_TIE_COMMUNITY="
    f"{largest_tie['community']}"
)

print(
    f"LARGEST_TIE_ROUTE_N="
    f"{largest_tie['route_n']}"
)

print()
print(
    "=== SCENARIO COMMUNITY-RANK TIES ==="
)

for sid in SCENARIOS:
    print()
    print(sid)

    groups = scenario_rank_group_counts[
        sid
    ]

    tied = [
        (
            rank,
            names,
        )
        for rank, names
        in sorted(
            groups.items()
        )
        if len(names) > 1
    ]

    if not tied:
        print(
            "NO_EQUAL_COMMUNITY_RANKS"
        )
    else:
        for rank, names in tied:
            print(
                f"rank={rank:.1f}"
                f"\tcommunities="
                + "|".join(
                    sorted(names)
                )
            )

lines = []

def add(text=""):
    lines.append(text)

add("NPT ROUTE TIE STRUCTURE")
add()
add("ROUTE_N=416")
add("COMMUNITY_N=16")
add(
    f"SINGLE_ROUTE_COMMUNITY_N="
    f"{len(single_route_communities)}"
)
add(
    f"MULTI_ROUTE_COMMUNITY_N="
    f"{len(multi_route_communities)}"
)
add(
    f"ROUTES_IN_MULTI_ROUTE_CONTEXT_TIES="
    f"{routes_in_multi_route_ties}"
)
add(
    f"ROUTES_IN_MULTI_ROUTE_CONTEXT_TIES_SHARE="
    f"{routes_in_multi_route_ties / 416.0:.6f}"
)
add(
    f"LARGEST_TIE_COMMUNITY="
    f"{largest_tie['community']}"
)
add(
    f"LARGEST_TIE_ROUTE_N="
    f"{largest_tie['route_n']}"
)
add()
add("COMMUNITY_ROUTE_TIE_GROUPS")

for row in tie_rows:
    add(
        f"{row['community']}"
        f"\troute_n={row['route_n']}"
        f"\tshare={row['route_share']:.6f}"
    )

add()
add("INTERPRETATION_BOUNDARY")
add(
    "ROUTE_CONTEXT_SCORE_IS_COMMUNITY_SCORE_PROPAGATED_TO_ROUTE=YES"
)
add(
    "ROUTES_WITHIN_SAME_COMMUNITY_HAVE_IDENTICAL_NUMERIC_CONTEXT_SCORE=YES"
)
add(
    "ROUTE_CONTEXT_SCORE_IS_PRECISE_ROUTE_PRIORITY_SCORE=NO"
)
add(
    "ROUTE_CONTEXT_SCORE_CAN_BREAK_WITHIN_COMMUNITY_TIES=NO"
)
add(
    "C8_ROUTE_USE_USED_TO_BREAK_TIES=NO"
)
add(
    "C5_RAIL_PRESENCE_USED_TO_BREAK_TIES=NO"
)
add(
    "OFFICIAL_IMPACT_USED_TO_BREAK_TIES=NO"
)
add(
    "ROUTE_DESCRIPTION_USED_TO_BREAK_TIES=NO"
)
add(
    "ARBITRARY_TIE_BREAKING_PERFORMED=NO"
)
add()
add(
    "OFFICIAL_BENCHMARK_ROLE=EXTERNAL_COMPARISON_ONLY"
)
add(
    "OFFICIAL_BENCHMARK_MUST_NOT_BE_USED_AS_MODEL_INPUT=YES"
)
add(
    "ROUTE_TIE_STRUCTURE_ANALYSIS_COMPLETE=YES"
)
add(
    "NEXT=DESIGN_OFFICIAL_PRIORITY_BENCHMARK_COMPARISON"
)

REPORT.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print()
print(
    "=== HASHES ==="
)

print(
    "route_scenario_context_scores_sha256="
    + sha256(
        ROUTE_OUT
    )
)

print(
    "route_tie_structure_table_sha256="
    + sha256(
        TIES_OUT
    )
)

print(
    "route_tie_structure_report_sha256="
    + sha256(
        REPORT
    )
)

print()
print("=" * 60)
print(
    "ROUTE_TIE_STRUCTURE_ANALYSIS_COMPLETE=YES"
)
print(
    "PRECISE_ROUTE_RANKING_CALCULATED=NO"
)
print(
    "ARBITRARY_TIE_BREAKING_PERFORMED=NO"
)
print(
    "OFFICIAL_BENCHMARK_COMPARISON_CALCULATED=NO"
)
print(
    "NEXT=DESIGN_OFFICIAL_PRIORITY_BENCHMARK_COMPARISON"
)
print("=" * 60)
