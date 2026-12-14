# DC02_0FE71A_s41556-020-0511-2 · FBP1 loss disrupts liver metabolism and promotes tumorigenesis through a hepatic stellate cell senescence secretome

- **Journal**: *Nature Cell Biology* (2020)
- **Paper DOI**: [10.1038/s41556-020-0511-2](https://doi.org/10.1038/s41556-020-0511-2)
- **PubPeer / Amendment**: [0FE71A](https://pubpeer.com/publications/0FE71A7354761CA1EA1C2013665153)
- **Source workbook**: `0FE71A_SourceData_Merged.xlsx` (non-image size: 0.051 MB ≤ 2 MB)
- **Highlighted Workbook**: [`0FE71A_SourceData_Merged.DataCheck-highlighted.xlsx`](./0FE71A_SourceData_Merged.DataCheck-highlighted.xlsx) (**689** findings / **1722** highlighted cells)
- **Strong evidence atlas (B0/B1)**: [`3.强证据图集_P0-P1.pdf`](./3.强证据图集_P0-P1.pdf) — 5 core P0/B0 diagrams / 6 pages
- **Preset / profile**: `all_available` + `expanded (digit_length=2)`

> Deterministic rule-based screening indicators and XML formula audits by **DataCheck CC** (`https://datacheck.cc`) for independent human verification only; does not constitute a conclusion of error or misconduct.

## Top rule counts

`shifted_sequence` 101 · `unordered_value_overlap` 97 · `unordered_scope_pool_similarity` 96 · `within_series_shared_fraction` 75 · `cross_scope_similarity` 59 · `identical_after_rounding` 30 · `affine_relation` 29 · `local_ratio_signature_reuse` 23

## Key Verified Findings (Formula Audit, PubPeer Reproduction & Extra Discoveries)

- **32 formula-derived experimental measurement cells verified (`P0/B0 · FORMULA-01 & 02`, Atlas `P2–P3/6`)**: Raw XML `<f>` audit across all 17 workbooks identifies 227 formula cells, including **32 individual observation cells** computed by averaging two other columns in the same group (`MOESM5` `Fig. 2a` 10 cells, `Fig. 2b` `L10:L14` entire Cre GTT curve, `MOESM12` `ED Fig. 2l` `Q48:Q55`, plus `Fig. 3k/5d/6g` and `ED Fig. 2h`) or adding `+1.2` g to week-20 weights (`MOESM12` `W55:Y55`), plus two `#DIV/0!` `TTEST` cells (`MOESM6!X12`, `MOESM8!K26`).
- **28/28 geometric-mean triplicates verified (`P0/B0 · GEOM-28`, Atlas `P4/6`)**: Every triplicate set across 7 genes × 4 conditions in `MOESM21_Sheet1` (`ED Fig. 9k`, `C22:N28`) satisfies `Rep 3 = sqrt(Rep 1 * Rep 2)` within `0.00007%`.
- **Cross-drug duplication & Sirius Red 22-value reuse reproduced (`P0/B0 · RE-003 & RE-019`, Atlas `P5–P6/6`)**: All 12 values in `MOESM9` `Fig. 6j` (D+Q) and `MOESM10` `Fig. 7g` (ICM) are identical (`I29 =TTEST(C29:G29,C30:G30,2,2)` omits column H), and 22 consecutive 3-decimal Sirius Red values repeat across `Fig. 3k`, `ED Fig. 9l`, and `ED Fig. 7f` (with a 5-value sequence repeated twice within `ED Fig. 7f` `C11:G11` and `U11:Y11`).
- **Additional DataCheck CC discoveries (`P0/B0 · RE-008`, Atlas `P6/6`)**: Exact 6-decimal two-column duplication in `MOESM19_Sheet1` (`ED Fig. 8e`, `B10:H13`, `C10:C13 = E10:E13` and `F10:F13 = H10:H13`, `p <= 2.17e-46`) and 12-cell 6-decimal block duplication between `MOESM4_Sheet1` `B22:E24` and `MOESM12_Sheet1` `B3:E5`.
