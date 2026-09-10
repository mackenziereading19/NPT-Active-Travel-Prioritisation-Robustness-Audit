# Source data and provenance

This directory contains frozen upstream source material and compact extracts
used by the NPT Active Travel Prioritisation Robustness Audit.

The public repository does not require every local upstream file to be
redistributed. Large source datasets may remain excluded by `.gitignore`;
their provenance and frozen hashes are documented here so that the analytical
lineage remains explicit.

## Provenance principles

- Upstream data are treated as source evidence, not project-authored data.
- SHA-256 values identify the exact local snapshots used in the frozen run.
- Source descriptions below reflect the project's frozen acquisition audits.
- A direct URL is included only where it is recorded in the frozen project
  evidence or otherwise explicitly preserved.
- No licence is inferred where the frozen audit does not explicitly establish
  one. Users should verify current source licensing before redistribution.
- Current upstream files may differ from the frozen snapshots used here.

## 1. NPT published active-travel prioritisation evidence

Purpose:
canonical 416-route candidate universe and official impact benchmark.

Frozen files:

- `raw/prioritised-routes-en.pdf`
- `raw/prioritised-routes-en.txt`

SHA-256:

- PDF:
  `59e11868c1668dcdfd8abbc27b93e65bfc1faf16ae900674f705365904334088`
- text extraction:
  `56ab5ed09771030e700590ac329830bbef151e0017e74b31169eed48e0be0b67`

The official impact classification is used only as an external benchmark.
It is not an input to the independent context model.

## 2. Census 2021 population

Frozen project source description:

- population source: Nomis Census 2021 TS001;
- boundary source: DataMapWales / ONS 2021 Output Areas.

Relevant files include:

- `C2_Census_2021_OA/census2021-ts001-oa.csv`
- `C2_Census_2021_OA/npt_candidate_oa_2021.geojson`
- `C2_Census_2021_Population/census2021-ts001-lsoa.csv`
- `C2_Census_2021_Population/census2021-ts001.zip`

The analysis uses Census 2021 usual-resident population.

The frozen QA notes that published OA and LSOA totals need not sum exactly
because separately constructed Census 2021 tables can differ slightly under
disclosure control. No rescaling was used to force equality.

A stable direct download URL was not preserved in the frozen acquisition
audit used for this release. Reacquisition should therefore use the named
official Nomis Census 2021 TS001 source and the official OA geography source,
with the reacquired snapshot independently checked before substitution.

## 3. Welsh Index of Multiple Deprivation 2025

Official source page recorded in the frozen audit:

https://www.gov.wales/welsh-index-multiple-deprivation-2025

Relevant files:

- `C2_WIMD_2025/raw/wimd_2025_source_page.html`
- `C2_WIMD_2025/raw/wimd-2025-index-and-domain-scores-by-small-area.ods`
- `C2_WIMD_2025/raw/wimd-2025-index-and-domain-ranks-by-small-area.ods`
- `C2_WIMD_2025/raw/postcode-to-wimd-rank-lookup_0.ods`
- `C2_WIMD_2025/raw/welsh-index-of-multiple-deprivation-wimd-2025-data-underlying-deep-dooted-deprivation-analysis.ods`
- `C2_WIMD_2025/SOURCE_MANIFEST.tsv`

The baseline C2 construct uses published WIMD 2025 overall **scores**, not
ranks. WIMD ranks are not treated as cardinal quantities.

## 4. Community and LSOA geography

The project used DataMapWales/ONS-derived geography during community,
Output Area and LSOA construction and QA.

Relevant local snapshots include:

- `C2_Community_Geography/communities_wales_wfs_capabilities.xml`
- `C2_Community_Geography/communities_wales.geojson`
- `C2_Geography_Discovery/datamapwales_geonode_wfs_capabilities.xml`
- `C2_Geography_Discovery/lsoa_2021_w_hwm.geojson`
- `C2_Geography_Discovery/lsoa_wales_2021_hwm.geojson`
- `C2_Geography_Discovery/bua_2022_wales.geojson`

The BUA geography was investigated but was not retained as the primary
community geography.

Large geography files are excluded from the initial public Git release by
default. Their current upstream licence and service endpoint should be checked
at reacquisition time.

## 5. NaPTAN February 2026

Frozen project source description:

- source: DataMapWales NaPTAN Wales February 2026;
- feature type: `geonode:naptan_wales_feb_26`.

Relevant files:

- `C5_NaPTAN_2026/naptan_wales_feb_26_wfs_capabilities.xml`
- `C5_NaPTAN_2026/naptan_npt_bbox.geojson`

The C5 construct uses active bus/coach access-node records per 1,000 frozen
Census 2021 residents.

Rail presence is retained only as an attribute and is not included in the
numeric criterion.

A stable direct WFS URL was not preserved in the frozen source-acquisition
audit used for this release. The named DataMapWales feature type should be
resolved against the current official service if the data are reacquired.

## 6. STATS19 road-safety data

Frozen project source description:

- source: Department for Transport road-safety open data;
- source system: STATS19;
- frozen input: collisions from the final 2021-2025 five-year extract.

Relevant files:

- `C10_STATS19_2021_2025/dft_collision_last_5_years.csv`
- `C10_STATS19_2021_2025/npt_route_community_collisions_2021_2025.csv`

The C10 baseline is reported personal-injury collisions per 1,000 frozen
community residents.

STATS19 does not capture every road incident, and the population-standardised
measure is not a traffic-exposure or route-specific risk rate.

The national collision CSV is intentionally excluded from the initial Git
release because of its size.

A stable direct download URL was not preserved in the frozen audit used for
this release. Reacquisition should use the current official Department for
Transport STATS19 road-safety open-data publication and independently verify
the resulting source snapshot.

## Frozen source hashes

| Relative path | SHA-256 |
|---|---|
| `raw/prioritised-routes-en.pdf` | `59e11868c1668dcdfd8abbc27b93e65bfc1faf16ae900674f705365904334088` |
| `raw/prioritised-routes-en.txt` | `56ab5ed09771030e700590ac329830bbef151e0017e74b31169eed48e0be0b67` |
| `C2_Census_2021_OA/census2021-ts001-oa.csv` | `b56b3571a4943e7e811c0263b2a5377b5a61a1ef1a48be6c5b399dba8825ef02` |
| `C2_Census_2021_OA/npt_candidate_oa_2021.geojson` | `0e99bd1364d277ae5bea3f92667ba763867abe74f82cb504b77ca855bde9d0e6` |
| `C2_Census_2021_Population/census2021-ts001-lsoa.csv` | `7e5ac5d537bac4bd414e50f2b584884a9f094d1db8a4fff9bb9fcef752378018` |
| `C2_Census_2021_Population/census2021-ts001.zip` | `b724c1208b7628c7c558156fcc619446486353a12d0b6e0bf388add225653dc6` |
| `C2_Community_Geography/communities_wales_wfs_capabilities.xml` | `4b076e486cd24b33b9056b0475147b9d14ffe5c22da7a4d4ad460b0bb7c17648` |
| `C2_Community_Geography/communities_wales.geojson` | `980dacd7e47021fec489842c9aad899d4e5237c29e3db8d4d17eed505030f9f2` |
| `C2_Geography_Discovery/bua_2022_wales.geojson` | `5cf19d17a924d9945d8a6efbccd71448a67f8a1dc17ab37ccdb0220da4c83a1b` |
| `C2_Geography_Discovery/bua_2022_wfs_capabilities.xml` | `ff349de55c88788fdfe198a6c493cdc8376bab9efe9648eda667136f58f4cfe4` |
| `C2_Geography_Discovery/datamapwales_geonode_wfs_capabilities.xml` | `def46d73bbe97eca3a0c2e669aa7ece7ec264f490e9845db9a9ec6a7e2b8b2b3` |
| `C2_Geography_Discovery/lsoa_2021_w_hwm.geojson` | `295e469d0bcf5f3147344d2e9f7ca516a944eadb8dc9549accc8223225e7542e` |
| `C2_Geography_Discovery/lsoa_wales_2021_hwm.geojson` | `a06efa1422b39e710f8c12d78269ddf7a9d10e4c612732024441c9f4b2fdff06` |
| `C2_WIMD_2025/raw/postcode-to-wimd-rank-lookup_0.ods` | `770b8131a1f828157a65a61f37c9c186c549b3f372964af07ce095979f2df72d` |
| `C2_WIMD_2025/raw/welsh-index-of-multiple-deprivation-wimd-2025-data-underlying-deep-dooted-deprivation-analysis.ods` | `db06cbd2aff4bb4b49a6f205da1136d8f3ad41042dadab1c4c56a4a0e5321f77` |
| `C2_WIMD_2025/raw/wimd_2025_source_page.html` | `9b0a5a3a53ef756297f59a734fa6264174f3524fc057331216fbc9ebc90aad9f` |
| `C2_WIMD_2025/raw/wimd-2025-index-and-domain-ranks-by-small-area.ods` | `755870f8a82f463c2d6cbd079ace00620f299714dc830aef67583145396613dc` |
| `C2_WIMD_2025/raw/wimd-2025-index-and-domain-scores-by-small-area.ods` | `fea4c483c261e8b4ff88d86a948395ca1a2b09a24447eece14910f6057677e28` |
| `C2_WIMD_2025/SOURCE_MANIFEST.tsv` | `41d2ca79dc34b0fc047a56c3f9407431c8e4e4dcac73cd96e6b6e77146039d7b` |
| `C5_NaPTAN_2026/naptan_npt_bbox.geojson` | `637a6a4c0ed4ca34150804949c9574e0ebfb43d1280271ecbf731f6b738461bb` |
| `C5_NaPTAN_2026/naptan_wales_feb_26_wfs_capabilities.xml` | `00ee452a782799adf276321928aaf85c4b85c6fa8e23009fdbef9a3f09f97e81` |
| `C10_STATS19_2021_2025/dft_collision_last_5_years.csv` | `8ce3f1290ea4830c041ddd737b543fb06b8667215208a101b4432005386072ec` |
| `C10_STATS19_2021_2025/npt_route_community_collisions_2021_2025.csv` | `4722fed2c6699b2214ce071f8b9c63caf23f1c30746304f680cdae6170d69b9f` |

## Public-release exclusions

The following large upstream datasets are excluded by default from Git:

- `C10_STATS19_2021_2025/dft_collision_last_5_years.csv`
- `C2_Census_2021_OA/npt_candidate_oa_2021.geojson`
- `C2_Community_Geography/communities_wales.geojson`
- `C2_Geography_Discovery/lsoa_2021_w_hwm.geojson`
- `C2_Geography_Discovery/lsoa_wales_2021_hwm.geojson`

Their exclusion is a repository-packaging decision, not deletion from the
local analytical workspace.

## Reproducibility boundary

Reacquired upstream files must not silently replace the frozen source
snapshots while claiming identical reproduction.

If a current source differs from the frozen SHA-256:

1. retain the new source as a distinct version;
2. record its acquisition date and hash;
3. rerun all dependent construction and QA;
4. treat any resulting analytical differences as a new project run.

SOURCE_PROVENANCE_DOCUMENTED=YES
DIRECT_URLS_INFERRED_WHERE_NOT_FROZEN=NO
LICENCE_TERMS_INFERRED_WHERE_NOT_FROZEN=NO
