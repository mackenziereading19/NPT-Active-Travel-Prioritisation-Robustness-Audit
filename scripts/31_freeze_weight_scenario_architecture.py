from pathlib import Path
import csv
import hashlib
import math

P = Path.home() / "Documents/NPT_Active_Travel_Prioritisation"

NORMALISED = P / "02_Data/community_normalised_evidence_matrix.csv"
ROUTE_NORMALISED = P / "02_Data/route_normalised_evidence_matrix.csv"
NORMALISATION_QA = P / "04_QA/NORMALISATION_ARCHITECTURE_FREEZE.txt"
PLAN = P / "00_Control/CRITERION_SOURCE_FEASIBILITY.md"

OUT = P / "00_Control/WEIGHT_SCENARIO_ARCHITECTURE.csv"
QA = P / "04_QA/WEIGHT_SCENARIO_ARCHITECTURE_FREEZE.txt"

EXPECTED = {
    NORMALISED:
        "788070fb62fb321eaf6c09a994c0278a0ac15692479b3c29715705ddd777daaf",
    ROUTE_NORMALISED:
        "9fc54b7e25e2e1f1f252913042a3985bac5a4a2d7ddd8715e6cd44e9701a948d",
    NORMALISATION_QA:
        "3cda98227bc18a6a2324261cd54afc16b8b0d4bcec622ffd68098fd40f340760",
    PLAN:
        "8d4b01fb0039239ac117c671511a3cc9964612eef0e98ec62a1c305c027716f5",
}

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

print("=" * 60)
print("NPT — WEIGHT / SCENARIO ARCHITECTURE")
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

for path in (OUT, QA):
    if path.exists():
        raise SystemExit(
            f"OUTPUT_ALREADY_EXISTS={path}"
        )

scenarios = [
    {
        "scenario_id": "S0_BALANCED",
        "scenario_role": "NEUTRAL_BENCHMARK_STRESS_TEST",
        "c1_weight": 0.25,
        "c2_weight": 0.25,
        "c5_weight": 0.25,
        "c10_weight": 0.25,
        "weight_provenance": "SYNTHETIC_EQUAL_WEIGHT_BENCHMARK",
    },
    {
        "scenario_id": "S1_POPULATION_EMPHASIS",
        "scenario_role": "OBJECTIVE_EMPHASIS_STRESS_TEST",
        "c1_weight": 0.55,
        "c2_weight": 0.15,
        "c5_weight": 0.15,
        "c10_weight": 0.15,
        "weight_provenance": "SYNTHETIC_DOMINANT_OBJECTIVE_TEST",
    },
    {
        "scenario_id": "S2_EQUITY_EMPHASIS",
        "scenario_role": "OBJECTIVE_EMPHASIS_STRESS_TEST",
        "c1_weight": 0.15,
        "c2_weight": 0.55,
        "c5_weight": 0.15,
        "c10_weight": 0.15,
        "weight_provenance": "SYNTHETIC_DOMINANT_OBJECTIVE_TEST",
    },
    {
        "scenario_id": "S3_PT_DEFICIT_EMPHASIS",
        "scenario_role": "OBJECTIVE_EMPHASIS_STRESS_TEST",
        "c1_weight": 0.15,
        "c2_weight": 0.15,
        "c5_weight": 0.55,
        "c10_weight": 0.15,
        "weight_provenance": "SYNTHETIC_DOMINANT_OBJECTIVE_TEST",
    },
    {
        "scenario_id": "S4_SAFETY_EMPHASIS",
        "scenario_role": "OBJECTIVE_EMPHASIS_STRESS_TEST",
        "c1_weight": 0.15,
        "c2_weight": 0.15,
        "c5_weight": 0.15,
        "c10_weight": 0.55,
        "weight_provenance": "SYNTHETIC_DOMINANT_OBJECTIVE_TEST",
    },
]

for row in scenarios:
    total = sum(
        row[field]
        for field in (
            "c1_weight",
            "c2_weight",
            "c5_weight",
            "c10_weight",
        )
    )

    if not math.isclose(
        total,
        1.0,
        rel_tol=0.0,
        abs_tol=1e-12,
    ):
        raise SystemExit(
            f"WEIGHT_SUM_FAIL={row['scenario_id']}|{total}"
        )

with OUT.open(
    "w",
    encoding="utf-8",
    newline="",
) as fh:
    fields = [
        "scenario_id",
        "scenario_role",
        "c1_weight",
        "c2_weight",
        "c5_weight",
        "c10_weight",
        "weight_provenance",
    ]

    writer = csv.DictWriter(
        fh,
        fieldnames=fields,
    )

    writer.writeheader()

    for row in scenarios:
        x = dict(row)

        for field in (
            "c1_weight",
            "c2_weight",
            "c5_weight",
            "c10_weight",
        ):
            x[field] = f"{x[field]:.6f}"

        writer.writerow(x)

lines = []

def add(text=""):
    lines.append(text)

add("NPT WEIGHT / SCENARIO ARCHITECTURE FREEZE")
add()
add("SCENARIO_N=5")
add("AUTHORITATIVE_WELSH_GOVERNMENT_WEIGHT_VECTOR_USED=NO")
add("SYNTHETIC_STRESS_TEST_WEIGHTS_USED=YES")
add("WEIGHTS_SUM_TO_ONE=YES")
add()
add("SCENARIOS")
add("S0_BALANCED=0.25|0.25|0.25|0.25")
add("S1_POPULATION_EMPHASIS=0.55|0.15|0.15|0.15")
add("S2_EQUITY_EMPHASIS=0.15|0.55|0.15|0.15")
add("S3_PT_DEFICIT_EMPHASIS=0.15|0.15|0.55|0.15")
add("S4_SAFETY_EMPHASIS=0.15|0.15|0.15|0.55")
add()
add("WEIGHT_ORDER=C1|C2|C5|C10")
add()
add("ROLE_BOUNDARY")
add("S0_EQUAL_WEIGHTS_ARE_OFFICIAL_POLICY_WEIGHTS=NO")
add("0.55_DOMINANT_OBJECTIVE_WEIGHTS_ARE_OFFICIAL_POLICY_WEIGHTS=NO")
add("SCENARIOS_ARE_ROBUSTNESS_STRESS_TESTS=YES")
add("SCENARIOS_ARE_NORMATIVE_VALUE_JUDGEMENTS=YES")
add("SCENARIOS_ARE_NOT_EMPIRICAL_CAUSAL_EFFECTS=YES")
add("C8_INCLUDED_IN_NUMERIC_WEIGHT_VECTOR=NO")
add("C5_RAIL_PRESENCE_INCLUDED_IN_NUMERIC_WEIGHT_VECTOR=NO")
add()
add("NORMALISATION_METHOD=COMMUNITY_PRIORITY_RANK_PERCENTILE")
add("MINMAX_ROBUSTNESS_RUN_REQUIRED_LATER=YES")
add()
add("COMPOSITE_SCORE_CALCULATED=NO")
add("ROUTE_RANKINGS_CALCULATED=NO")
add("MCDA_RESULTS_CALCULATED=NO")
add()
add("WEIGHT_SCENARIO_ARCHITECTURE_FROZEN=YES")
add("NEXT=CALCULATE_SCENARIO_SCORES_AND_RANK_STABILITY")

QA.write_text(
    "\n".join(lines) + "\n",
    encoding="utf-8",
)

print("SCENARIO_N=5")

for row in scenarios:
    print(
        f"{row['scenario_id']}"
        f"\tC1={row['c1_weight']:.2f}"
        f"\tC2={row['c2_weight']:.2f}"
        f"\tC5={row['c5_weight']:.2f}"
        f"\tC10={row['c10_weight']:.2f}"
    )

print()
print("=== HASHES ===")
print(
    "weight_scenario_architecture_sha256="
    + sha256(OUT)
)
print(
    "weight_scenario_freeze_qa_sha256="
    + sha256(QA)
)

print()
print("=" * 60)
print("WEIGHT_SCENARIO_ARCHITECTURE_FROZEN=YES")
print("AUTHORITATIVE_POLICY_WEIGHT_VECTOR_USED=NO")
print("SYNTHETIC_STRESS_TEST_WEIGHTS_USED=YES")
print("COMPOSITE_SCORE_CALCULATED=NO")
print("ROUTE_RANKINGS_CALCULATED=NO")
print("MCDA_RESULTS_CALCULATED=NO")
print("NEXT=CALCULATE_SCENARIO_SCORES_AND_RANK_STABILITY")
print("=" * 60)
