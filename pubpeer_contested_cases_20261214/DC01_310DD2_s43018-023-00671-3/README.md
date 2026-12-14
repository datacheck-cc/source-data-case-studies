# DC01_310DD2_s43018-023-00671-3 · Blocking methionine catabolism induces senescence and confers vulnerability to GSK3 inhibition in liver cancer

- **Journal**: *Nature Cancer* (2024)
- **Paper DOI**: [10.1038/s43018-023-00671-3](https://doi.org/10.1038/s43018-023-00671-3)
- **PubPeer / Amendment**: [310DD2](https://pubpeer.com/publications/310DD29A842B6474F3C24FDCE90421)
- **Source workbook**: `310DD2_SourceData_Merged.xlsx` (non-image size: 0.033 MB ≤ 2 MB)
- **Highlighted Workbook**: [`310DD2_SourceData_Merged.DataCheck-highlighted.xlsx`](./310DD2_SourceData_Merged.DataCheck-highlighted.xlsx) (**387** findings / **1088** highlighted cells)
- **Strong evidence atlas (B0/B1)**: [`3.强证据图集_P0-P1.pdf`](./3.强证据图集_P0-P1.pdf) — 5 core P0/B0 diagrams / 6 pages
- **Preset / profile**: `all_available` + `expanded (digit_length=2)`

> Deterministic rule-based screening indicators and XML formula audits by **DataCheck CC** (`https://datacheck.cc`) for independent human verification only; does not constitute a conclusion of error or misconduct.

## Top rule counts

`unordered_scope_pool_similarity` 35 · `percentage_subtype_sum_consistency` 28 · `shifted_sequence` 27 · `within_series_shared_fraction` 27 · `identical_column` 26 · `local_constant_difference_family` 25 · `unordered_value_overlap` 25 · `constant_delta` 23

## Key Verified Findings (Formula Audit, PubPeer Reproduction & Extra Discoveries)

- **Embedded Excel arithmetic formulas verified (`P0/B0 · FORMULA-01`, Atlas `P2/6`)**: Raw worksheet XML audit of `43018_2023_671_MOESM33_ESM.xlsx` (`Extended Data Fig. 9g`, `B40:I45`) confirms **39 of 48** animal body-weight cells store live Excel formulas (`37` constant-addition formulas such as `=B40+0.1`, `=E40+0.4`, `=I43+0.3` plus `C41=B41` and `C44=B44`; 41 total formula cells across the 16 workbooks).
- **Cross-species sequence reuse reproduced (`P0/B0 · RE-026`, Atlas `P3/6`)**: `MOESM8_Sheet1` (`Fig. 2a`, human HCC `B5:B14`, `B20:B32`, `B16:B17`) matches **27 of 28** mouse HCC measurements in `MOESM20_Sheet1` (`ED Fig. 2a`, `Myc;p53` `D2:M2, O2:P2` and `DEN` `D4:E4, F4:R4`).
- **Cross-experiment constant offsets, identical triplicates & 4× rearrangements reproduced (`P0/B0`, Atlas `P4–P6/6`)**: Reproduces `+80` (`MOESM18` `ED Fig. 1e`), `+1` (`MOESM21 ↔ MOESM23`), `−2 / −3` (`MOESM25 ↔ MOESM27`), identical triplicates `55, 48, 53` across `BIO` and `CHIR99021` (`MOESM29` `RE-005`), exact `4×` rearranged Day 6 vs Day 4 counts (`MOESM31` `RE-012`), and selective FIDAS-5 endpoint volume reductions including exact `−100` (`MOESM16 ↔ MOESM33` `RE-007`).
- **Additional DataCheck CC discoveries**: High-density within-block collisions in `MOESM23` `B2:G7` (`RE-076`, 20/24 cells, 28 pairs, `p <= 1.44e-184`) and `MOESM21` `C12:K21` (`RE-004`, 16/35 cells, 20 pairs, `p <= 8.98e-22`), exact `B = 10 × A` cross-sheet column scaling (`RE-028..031`), and 6-decimal 4-tuple row duplication in `MOESM10` (`RE-011`).
