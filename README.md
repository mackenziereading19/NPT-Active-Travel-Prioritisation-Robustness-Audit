# NPT Active Travel Prioritisation Robustness Audit

Independent reproducible decision-support audit of public active-travel
prioritisation evidence in Neath Port Talbot.

## What this project tests

The project asks how robust priority conclusions are to alternative:

- policy-value weights;
- equity emphasis;
- public-transport deficit emphasis;
- road-safety emphasis;
- population emphasis;
- normalisation choices.

It does **not** attempt to reproduce the official NPT or Transport for Wales
prioritisation model.

## Key findings

- Priority conclusions are materially sensitive to weighting choices.
- The largest observed community rank range across weight scenarios is
  **11 places**.
- The largest normalisation-driven movement is **6 places**.
- Independent context and the official `VERY_HIGH`/`HIGH` route profile show
  positive but incomplete association across all five scenarios.
- **Port Talbot** is the sole robust-alignment case.
- **415 of 416 routes** sit inside multi-route community-context ties, so a
  precise independent 1-to-416 route ranking is not defensible.

![Community rank sensitivity across five weight scenarios](05_Output/figures/01_weight_sensitivity.svg)

*Best-to-worst community ranks across five synthetic policy-weight scenarios. These ranges describe sensitivity to alternative weighting assumptions, not statistical confidence intervals or official route priorities.*

See:

- [`05_Output/REPORT.md`](05_Output/REPORT.md)
- [`05_Output/KEY_FINDINGS.csv`](05_Output/KEY_FINDINGS.csv)

## Evidence architecture

The final numeric model uses four community-level contextual criteria:

- C1 — Census 2021 population context;
- C2 — WIMD 2025 deprivation/equity context;
- C5 — active bus/coach access-node provision per 1,000 residents, inverted to
  represent provision deficit;
- C10 — STATS19 reported personal-injury collisions per 1,000 residents.

Route use is retained as a categorical attribute only.

Five other criteria were deferred because route-level evidence was not
defensible or complete.

## Scenario design

Five synthetic stress-test weight scenarios are used:

- balanced;
- population emphasis;
- equity emphasis;
- public-transport deficit emphasis;
- road-safety emphasis.

These are not official policy weights.

## Reproducibility

The repository preserves:

- source provenance and hashes;
- canonical criterion-construction rules;
- normalisation architecture;
- weight scenarios;
- robustness analyses;
- benchmark comparison;
- route-tie limitations;
- canonical Python scripts;
- QA artifacts.

The frozen analytical environment used:

- Python 3.14.6
- GDAL 3.13.0

See [`01_Source/README.md`](01_Source/README.md) for source provenance.

## Repository structure

- `00_Control/` — frozen scope, methodology and decision rules
- `01_Source/` — source provenance and compact frozen inputs
- `02_Data/` — derived analytical tables
- `03_Analysis/` — reserved analysis workspace
- `04_QA/` — validation and robustness records
- `05_Output/` — public report, figures and compact findings
- `scripts/` — canonical reproducible scripts

## Claim boundaries

This project does not claim:

- to reproduce NPT or Transport for Wales internal methodology;
- that synthetic weights are official policy weights;
- that community context scores estimate route-level benefits;
- that mismatch proves official prioritisation is wrong;
- that reported collisions are causal route-safety effects;
- that exact route construction costs are known;
- that one uniquely correct route ordering exists.

## Status

Analytical phase complete and frozen.

Public packaging is designed to preserve the frozen evidence rather than
reopen the model.
