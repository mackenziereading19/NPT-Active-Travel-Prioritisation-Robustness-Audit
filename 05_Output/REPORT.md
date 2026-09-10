# NPT Active Travel Prioritisation Robustness Audit

## Executive summary

This independent reproducible audit tests how sensitive public active-travel
priority conclusions in Neath Port Talbot are to alternative value weights and
normalisation choices using public contextual evidence.

The analysis does **not** reproduce the official NPT or Transport for Wales
prioritisation method and does not claim to identify one uniquely correct
route ordering.

The central finding is that priority conclusions are materially
**value-dependent**.

- The largest observed best-to-worst community rank range across the five
  frozen weight scenarios is **11 places**.
- The communities with that largest movement are
  **Blaengwrach, Gwynfi and Croeserw, Margam, Tonna**.
- Changing from canonical rank-percentile normalisation to min-max produces a
  maximum local movement of **6 places**.
- Independent community context and the official share of
  `VERY_HIGH`/`HIGH` routes remain positively associated across all five
  scenarios, with community-level Spearman coefficients from
  **0.408 to 0.707**.
- **Port Talbot** is the sole robust-alignment case.
- **415 of 416 routes (99.76%)** sit inside multi-route community-context
  ties. A precise independent route ranking from 1 to 416 would therefore be
  artificial.

The useful decision-support question is consequently not “which route is
objectively first?” but **which priority conclusions survive plausible
changes in values and methods, and where is additional route-level evidence
most needed?**

## 1. Research question

> How robust are public active-travel priority conclusions in Neath Port
> Talbot to alternative policy weights, equity objectives, normalisation
> choices, resource or cost proxies, budget constraints and uncertainty
> assumptions?

The final feasible audit is narrower than the initial question because
credible route-specific 2026 geometry and cost evidence were not publicly
recoverable. The implemented model therefore concentrates on defensible
community-context evidence and explicitly preserves those limitations.

## 2. Analytical universe

The frozen universe contains **416 published routes**.

Independent numeric evidence is available at the level of **16 route
communities**, so routes in the same community inherit the same numeric
context values.

Four independent numeric criteria were retained:

1. **C1 — population context:** Census 2021 usual-resident population.
2. **C2 — equity context:** population-weighted WIMD 2025 overall score.
3. **C5 — public-transport deficit context:** active NaPTAN bus/coach access
   nodes per 1,000 residents, with lower provision mapped to higher priority
   context.
4. **C10 — road-safety context:** reported STATS19 personal-injury collisions
   during 2021–2025 per 1,000 residents.

Route use is retained as a categorical attribute only. It is not converted
into a numeric preference.

## 3. Normalisation

The canonical transformation is **community priority rank percentile**.

A min-max transformation is retained as a robustness alternative.

Rank percentile was selected to avoid assigning strong cardinal meaning to
relative WIMD spacing and to reduce leverage from extreme community values.

![Normalisation robustness](figures/02_normalisation_robustness.svg)

Across the five weight scenarios, rank-percentile and min-max community
rankings remain broadly similar, but local changes are material. The maximum
observed normalisation-driven movement is **6 places**.

Normalisation is therefore a secondary source of uncertainty rather than a
negligible modelling choice.

## 4. Weight scenarios

Five synthetic scenarios were frozen before the outcome comparison:

| Scenario | C1 population | C2 equity | C5 PT deficit | C10 safety |
|---|---:|---:|---:|---:|
| Balanced | 0.25 | 0.25 | 0.25 | 0.25 |
| Population emphasis | 0.55 | 0.15 | 0.15 | 0.15 |
| Equity emphasis | 0.15 | 0.55 | 0.15 | 0.15 |
| PT-deficit emphasis | 0.15 | 0.15 | 0.55 | 0.15 |
| Safety emphasis | 0.15 | 0.15 | 0.15 | 0.55 |

These are **stress-test weights**, not Welsh Government, NPT or Transport for
Wales policy weights.

![Weight sensitivity](figures/01_weight_sensitivity.svg)

The largest best-to-worst movement is **11 places**. This
occurs for **Blaengwrach, Gwynfi and Croeserw, Margam, Tonna**.

The ordering of communities therefore depends materially on the value
judgement embedded in weighting.

## 5. External official benchmark

Official published impact classes are kept entirely outside the independent
model.

The benchmark compares each community's independent context position with its
share of published routes classified `VERY_HIGH` or `HIGH`.

![Official benchmark alignment](figures/03_official_alignment.svg)

The association remains positive under every frozen scenario, ranging from
**Spearman 0.408 to 0.707**.

This indicates broad but incomplete alignment. It does **not** validate either
system as a causal or uniquely correct measure of route benefit.

## 6. Alignment and mismatch

![Alignment classification](figures/04_alignment_classification.svg)

### Robust alignment

**Port Talbot**

Port Talbot enters the model top five under all five weight scenarios and has
the highest official `VERY_HIGH`/`HIGH` route share.

### Conditional alignment

**Coedffranc, Glynneath, Neath**

These communities align strongly with the published impact profile under
several, but not all, value structures. Their apparent priority is therefore
conditional on the objective being emphasised.

### High-context / lower-official mismatch

**Blaengwrach, Blaenhonddan, Cymer and Glyncorrwg, Gwynfi and Croeserw, Margam, Pontardawe, Tonna**

These communities enter the independent top five under at least one scenario
but sit outside the official top-five communities by high-impact route share.

This is **not evidence that the official assessment is wrong**. It identifies
contexts where population, deprivation, public-transport deficit or reported
road-safety evidence creates a stronger priority signal than is apparent in
the published route-impact composition.

### Lower-context / high-official mismatch

**Cwmavon**

Cwmavon is the sole case. Its relatively strong official route-impact profile
is not reproduced by the four community-context criteria, indicating that
route-specific factors absent from the independent model may matter.

## 7. Why a precise route ranking is not produced

Of the 416 routes, **415 are members of communities containing more than one
candidate route**.

C1, C2, C5 and C10 are constant within community.

Consequently the available independent evidence cannot distinguish, for
example, one Neath candidate from another Neath candidate. Assigning unique
positions from 1 to 416 would require arbitrary tie-breaking or importing the
official outcome into the model.

Neither is done.

The resulting route-level file therefore contains **community-context scores
propagated to routes**, not precise route-priority estimates.

## 8. Deferred evidence

Five initially considered dimensions remain deferred:

- **C3 — schools:** route geometry is required for defensible route
  attribution.
- **C4 — employment:** route geometry is required.
- **C6 — existing active-travel network relationship:** historical/approved
  geometry cannot substitute for exact 2026 candidate geometry.
- **C7 — gap quality:** no reproducible classification rule was frozen.
- **C9 — cost/resource:** no credible route-specific cost or complete length
  proxy was available.

No construction cost has been invented and no knapsack/budget optimisation is
reported.

## 9. Interpretation

The audit supports four main conclusions.

First, **policy-value weighting materially changes priority conclusions**.
This is the dominant source of instability tested here.

Second, **normalisation matters locally**. It does not overturn the broad
structure of every scenario, but individual communities can move several
places.

Third, there is **real but incomplete agreement** between independent
community context and the published official impact profile.

Fourth, the most important remaining information gap is **route-level
evidence**. Community-context indicators can identify where additional
scrutiny may be valuable, but they cannot determine which specific route
inside a community should be delivered first.

## 10. Decision-support use

The most defensible use of this analysis is to ask:

- Which communities remain high priority under materially different value
  assumptions?
- Which communities emerge only when equity, public-transport deficit,
  population or safety is emphasised?
- Where do independent contextual signals and the published route-impact
  profile diverge?
- Which decisions would benefit most from additional route-level geometry,
  destination, network-gap or cost evidence?

The analysis should not be used as an automated replacement for scheme
appraisal.

## 11. Reproducibility

The repository records:

- frozen source hashes;
- criterion construction decisions;
- normalisation rules;
- synthetic weight scenarios;
- sensitivity analyses;
- benchmark rules;
- route-tie limitations;
- canonical Python scripts;
- final analytical QA.

The frozen environment used **Python 3.14.6** and **GDAL 3.13.0**.

Large upstream source datasets are not intended to be committed to the public
repository by default. Their provenance and hashes are documented in
`01_Source/README.md`.

## 12. Key claim boundaries

This project does **not** claim:

- to reproduce the official NPT or Transport for Wales prioritisation method;
- that synthetic weights are official policy weights;
- that community context scores estimate route-level benefits;
- that mismatch demonstrates official error;
- that reported collisions represent causal route-safety effects;
- that exact construction costs are known;
- that one uniquely correct 1-to-416 route ranking exists.

## Compact outputs

- `KEY_FINDINGS.csv`
- `figures/01_weight_sensitivity.svg`
- `figures/02_normalisation_robustness.svg`
- `figures/03_official_alignment.svg`
- `figures/04_alignment_classification.svg`

The detailed analytical lineage is preserved under `00_Control/`,
`02_Data/`, `04_QA/` and `scripts/`.

---

**Status:** analytical findings frozen; public packaging only.
