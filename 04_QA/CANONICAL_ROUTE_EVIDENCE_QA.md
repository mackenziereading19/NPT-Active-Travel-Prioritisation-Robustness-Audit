# Canonical Route Evidence QA

## State

PASS — MULTILINE REPAIR PROMOTED

## Source

Official NPT published prioritisation evidence.

## Canonical universe

416 unique published route IDs:

- 415 `FR-` prefixed routes;
- 1 `NPT-` prefixed route (`NPT-PT-SU056`).

## Source-universe correction

The earlier 415-route feasibility count recognised only `FR-` identifiers.

Implementation QA identified the additional valid published route
`NPT-PT-SU056`.

This correction occurred before MCDA scoring.

## Multiline extraction repair

PDF text extraction split some logical table rows across multiple physical
text lines.

A deterministic source-block repair was therefore applied only to fields
that were blank in the initial canonical extraction.

Repairs:

- 79 cells;
- 73 routes;
- 13 settlement cells;
- 66 description cells.

No previously populated settlement or description value was overwritten.

Protected fields were unchanged:

- published order;
- route ID;
- section;
- route use;
- impact class;
- impact ordinal.

A deterministic hyphen-continuation rule was applied where a settlement
fragment ended in `-` before continuing on the next extracted line.

No manual route-by-route transcription was used.

## Final assertions

- route rows = 416;
- unique route IDs = 416;
- published order = 1–416 contiguous;
- missing settlement = 0;
- missing route use = 0;
- missing description = 0;
- duplicate route IDs = 0;
- protected-field changes = 0;
- manual transcription = NO;
- MCDA scoring performed = NO.

## Published impact counts

- Very High = 86;
- High = 84;
- Medium = 79;
- Low = 92;
- Very Low = 75.

## Evidence boundary

The canonical table does not contain:

- Transport for Wales numerical weighted scores;
- unpublished 2026 draft route geometry;
- exact construction cost;
- inferred modal-shift effects;
- causal treatment effects.

## Next gate

Freeze the canonical public evidence table and begin criterion-source
feasibility before constructing any MCDA scores.
