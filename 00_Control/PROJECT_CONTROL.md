# NPT Active Travel Prioritisation Robustness Audit

## State

IMPLEMENTATION — GO

## Project type

Independent reproducible technical demonstrator.

## Core question

How robust are public active-travel priority conclusions in Neath Port Talbot
to alternative policy weights, equity objectives, normalisation choices,
resource or cost proxies, budget constraints and uncertainty assumptions?

## Decision context

The project examines a public active-travel prioritisation problem in which
multiple candidate routes compete for limited resources and policy objectives
may conflict.

The purpose is to demonstrate transparent spatial decision support rather
than to identify a uniquely correct investment programme.

## Public benchmark

The published Neath Port Talbot / Transport for Wales prioritisation evidence
will be treated as an external benchmark.

It will not be used as a target that the independent model must reproduce.

## Frozen feasibility evidence

- feasibility verdict: GO;
- official 2026 prioritisation artefacts acquired and hash-frozen;
- published prioritisation universe: 416 unique ATNM route IDs;
- 2026 change documentation: 34 unique route IDs;
- all 34 changed-route IDs occur in the prioritisation universe;
- route-level numerical TfW weighted scores are not publicly exposed in the
  acquired artefacts;
- exact 2026 draft route vectors are not publicly recoverable through the
  tested WFS interfaces;
- no manual geometry transcription is authorised.

## Geometry boundary

2026_DRAFT_VECTOR_GEOMETRY_PUBLICLY_RECOVERABLE=NO

The implementation must not silently substitute older geometry and describe
it as the 2026 draft network.

Any approved/current ATNM vector data used for spatial analysis must have its
temporal status and route-identity join explicitly documented.

## Intended capability

The project is designed to demonstrate:

- spatial decision support;
- multi-criteria decision analysis;
- sensitivity analysis;
- ranking robustness;
- constrained portfolio optimisation;
- equity / efficiency trade-off analysis;
- transparent treatment of incomplete decision evidence.

## Claim boundary

The project will not claim:

- reproduction of Transport for Wales' internal scoring implementation;
- reproduction of unpublished route-level weighted scores;
- possession of unpublished 2026 draft route vectors;
- exact construction costs without suitable source evidence;
- predicted modal shift from a prioritisation score;
- causal effects of proposed routes;
- that divergence from the official ranking demonstrates official error;
- existence of one objectively correct investment portfolio.

## Implementation discipline

- evidence and methodology are frozen before inspecting model results where
  outcome-sensitive choices could arise;
- all transformations must be scripted;
- source artefacts must be hash-manifested;
- assumptions must be explicit;
- proxy variables must be labelled as proxies;
- uncertainty must be propagated rather than hidden;
- no manual route geometry digitisation;
- no contact with NPT during the analytical build unless separately authorised.

## Current gate

Freeze criterion-source feasibility and determine which independent route-level or proxy criteria can be constructed defensibly before any MCDA scoring.

## Pre-analysis universe correction

On 2026-09-09, canonical-table QA identified one valid published route,
`NPT-PT-SU056`, that had been excluded from the feasibility count because the
earlier regex recognised only `FR-` prefixes.

The frozen analytical universe is therefore 416 published routes:

- 415 `FR-` routes;
- 1 `NPT-` route.

This correction occurred before any MCDA scoring or result inspection.

SOURCE_UNIVERSE_CORRECTION=415_TO_416
CORRECTION_OUTCOME_BLIND=YES

## Canonical public evidence freeze

The canonical public evidence table has passed QA and is frozen at 416
published route candidates.

The extraction repair:

- filled 13 previously blank settlement cells;
- filled 66 previously blank description cells;
- changed 79 cells across 73 routes;
- changed no previously populated values;
- changed no protected fields;
- used no manual route-by-route transcription.

The next implementation phase is criterion-source feasibility.

CANONICAL_PUBLIC_EVIDENCE_TABLE_FROZEN=YES
CANONICAL_ROUTE_N=416
MCDA_RESULTS_CALCULATED=NO
