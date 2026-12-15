# DC01_B94E73_s41467-026-71857-3 · White adipose atrophy exacerbates cold stress and accelerates aging in male mice

- **Journal**: *Nature Communications* (2026)
- **Paper DOI**: [10.1038/s41467-026-71857-3](https://doi.org/10.1038/s41467-026-71857-3)
- **PubPeer**: [B94E73](https://pubpeer.com/publications/B94E738BC97737A0E21157C25DEB8E)
- **Source workbook**: `B94E73_SourceData_Merged.xlsx` (non-image size: 0.059 MB ≤ 2 MB)
- **Highlighted Workbook**: [`B94E73_SourceData_Merged.DataCheck-highlighted.xlsx`](./B94E73_SourceData_Merged.DataCheck-highlighted.xlsx) (**2518** findings / **4722** highlighted cells / **772** cross-sheet findings)
- **Strong evidence atlas (B0/B1)**: [`3.强证据图集_P0-P1.pdf`](./3.强证据图集_P0-P1.pdf) — 55 core B0/B1 diagrams / 91 pages
- **Preset / profile**: `all_available` + `expanded (digit_length=2)`

> Deterministic rule-based screening indicators by **DataCheck CC** (`https://datacheck.cc`) for independent human verification only; does not constitute a conclusion of error or misconduct.

## Top rule counts

`unordered_value_overlap` 1564 · `unordered_pool_reuse` 446 · `within_series_value_repeat` 155 · `within_series_digit_reuse` 127 · `shifted_sequence` 76 · `paired_value_copy` 54 · `local_ratio_relation` 25 · `z_score_outlier` 24 · `digit_distribution_anomaly` 14 · `block_value_duplication` 5 · `cross_scope_decimal_tail_reuse` 5 · `pair_linear_relation` 5

## Key Verified Findings (PubPeer Reproduction & Extra Discoveries)

- **PubPeer cross-tissue, cross-treatment & 526-pair longitudinal body-weight duplications reproduced (`RE-004`, `RE-015`, `RE-018/020`, Atlas `P15/91`, `P55/91`, `P74/91`, `P80/91`)**: Exact 7/8 6-decimal match in `Figure 6` `Pparg` between BAT (`B21:H21`) and iWAT (`B29:H29`), 4/4 intradermal fat thickness match between `Figure 4!G54:J54` (`30 °C`) and `Figure S3!G26:J26` (`Celecoxib`), 4/4 weight match in `Figure S3!B20:E20 ↔ B21:E21`, and 526 matching pairs across 10 column pairs (`C29:H84 ↔ Q29:V84` = 336/336 plus `L/Z`, `N/AB`, `P/AD`, `O/AE`) and week-shifted columns (`X33:X83 = J34:J84`, `AA61:AA83 = L58:L80`) in `Figure 3`.
- **Additional DataCheck CC discovery — Cross-figure qPCR block reuse (`P0/B0 · RE-001`, Atlas `P4/91`) & shifted `+0.10 / +0.01 / +0.04` 5-decimal tail reuse (`P0/B0 · RE-002 & RE-003`, Atlas `P8/91` & `P10/91`)**: `Figure 4` (`22 °C`) and `Figure 7` (`CTL`) share 15 paired 6–7 decimal qPCR series (`B59:D64 ↔ B66:D71`, `G60:I64 ↔ G67:I71`, `C8:D12 ↔ E66:F70`, `I9:J13 ↔ J67:K71`). Between `Figure 7!C2:J6` and `Figure 8!B18:I22` (row offset `+16`, col offset `-1`), 8 altered cells differ by exact `+0.10`, `+0.01`, or `+0.04` while preserving identical 4–5 digit decimal tails (`1.197633 → 1.297633`, `2.255887 → 2.355887`, `0.730438 → 0.830438`, `3.128868 → 3.228868`), alongside direct `Cox1` and `Il1a/Il6` copies.
- **Additional DataCheck CC discoveries across `Figure 1`, `Figure 4`, `Figure 8`, and `Figure S3` (`RE-007`, `RE-009`, `RE-010`, `RE-012`, Atlas `P25/91`, `P29/91`, `P38/91`, `P47/91`)**: Exact 8/8 4-decimal copy between `Figure 1!8M (μm)` (`B91:I91`) and `Figure 4!Chow diet` (`B185:I185`), exact 6/6 copy in `Multilocular adipocyte (%)` between `Figure 4.a!B3:G3` and `Figure 4.j!B68:D68, F68:H68` (`RE-010`), and cross-sheet copies in `Figure 1 ↔ Figure S3` (`RE-007`) and `Figure 1 ↔ Figure 8` echocardiography `Ejection Fraction (%)` & `Fractional shortening (%)` (`B106:D107, H106:J107 ↔ B35:D36, H35:J36`, `RE-012`). Time-axis index columns (`week 9..48`, `1..48 hr`) and short integer body-weight segments (`RE-019`) are excluded as normal index/low-precision overlaps.
