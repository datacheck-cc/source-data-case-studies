# DC03_145506_s42255-026-01455-6 · SLC6A6 imports taurine into mitochondria to sustain mitochondrial translation and tumour growth

- **Journal**: *Nature Metabolism* (2026)
- **Paper DOI**: [10.1038/s42255-026-01455-6](https://doi.org/10.1038/s42255-026-01455-6)
- **PubPeer / Amendment**: [Correction 01585-x](https://doi.org/10.1038/s42255-026-01585-x)
- **Source workbook**: `145506_SourceData_Merged.xlsx` (non-image size: 0.052 MB ≤ 2 MB)
- **Highlighted Workbook**: [`145506_SourceData_Merged.DataCheck-highlighted.xlsx`](./145506_SourceData_Merged.DataCheck-highlighted.xlsx) (**2700** findings / **2476** highlighted cells)
- **Strong evidence atlas (B0/B1)**: [`3.强证据图集_P0-P1.pdf`](./3.强证据图集_P0-P1.pdf) — 5 core P0/B0 diagrams / 6 pages
- **Preset / profile**: `all_available` + `expanded (digit_length=2)`

> Deterministic rule-based screening indicators and XML formula audits by **DataCheck CC** (`https://datacheck.cc`) for independent human verification only; does not constitute a conclusion of error or misconduct.

## Top rule counts

`unordered_scope_pool_similarity` 762 · `cross_scope_similarity` 585 · `identical_column` 514 · `unordered_value_overlap` 385 · `within_series_shared_fraction` 134 · `cross_sheet_position_identical` 98 · `identical_after_rounding` 82 · `within_col_value_duplication` 32

## Key Verified Findings (Formula Audit, PubPeer Reproduction & Extra Discoveries)

- **Post-correction power-law derivation in `MOESM18` (`P0/B0 · FORMULA-7C`, Atlas `P2/6`)**: Following Author Correction `10.1038/s42255-026-01585-x` (which updated `Fig. 7a, 7j` and stripped raw `<f>` tags), all **45 cells** (15 consecutive mitochondrial genes × 3 replicates) in live `MOESM18_Sheet1` `Fig. 7c` (`B24:D38` A549 Ctrl vs `J24:L38` H1299 Ctrl) satisfy `H1299 = A549^0.65726515` to 9 decimal places.
- **Post-correction linear column transformation in `MOESM18` (`P0/B0 · FORMULA-7F`, Atlas `P3/6`)**: In live `MOESM18_Sheet1` `Fig. 7f` (`B69:E75` Ctrl vs `H69:K75` KRN2), 28 seven-decimal tumour-volume entries across Days 16–28 satisfy `Y = 1.02145632 * X - c_t` (`residual <= 3e-7` on 27/28 cells, with keyboard-pattern constants `1.02145632`, `3.21456385`, `15.21456345`, `25.12365406`, `65.21365238`).
- **9-decimal tail reuse across cell lines (`P0/B0 · TAIL-6D`, Atlas `P4/6`)**: In `MOESM16_Sheet1` `Fig. 6d`, all 6 cells of `H17:J18` (A549 `shNFAT5-2`) and `E22:G23` (Huh7 `shNFAT5-1`) share identical trailing 6–7 decimal digits while differing by exact `±0.01` to `+0.03`.
- **Cross-cancer `±100/±200` shifts, cross-paper tumour-volume reuse & digit-insertion patterns (`P0/B0 · RE-039 & RE-092`, Atlas `P5–P6/6`)**: `MOESM8_Sheet1` `Fig. 2j` exhibits exact `±100/±200` mm³ shifts between A549 and Huh7 xenografts (`RE-039`); 8 multi-decimal tumour volumes match the senior author's 2024 *Nature Cancer* (`10.1038/s43018-023-00671-3`) Hep3B dataset verbatim; and `MOESM22` (`ED Fig. 2a`) / `MOESM32` (`ED Fig. 9a`) show 8–10-digit decimal string prepending and insertion (`RE-092`).
