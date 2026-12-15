# DC01_F5A010_j-cmet-2026-03-002 · The gut microbiota alleviates depression by remodeling gut-brain energy metabolism

- **Journal**: *Cell Metabolism* (2026)
- **Paper DOI**: [10.1016/j.cmet.2026.03.002](https://doi.org/10.1016/j.cmet.2026.03.002)
- **PubPeer**: [F5A010](https://pubpeer.com/publications/F5A0107B046E702FF06EC5497D9779)
- **Source workbook**: `F5A010_SourceData_Merged.xlsx` (non-image size: 0.579 MB ≤ 2 MB)
- **Highlighted Workbook**: [`F5A010_SourceData_Merged.DataCheck-highlighted.xlsx`](./F5A010_SourceData_Merged.DataCheck-highlighted.xlsx) (**2519** findings / **63447** highlighted cells / **144** cross-sheet findings)
- **Strong evidence atlas (B0/B1)**: [`3.强证据图集_P0-P1.pdf`](./3.强证据图集_P0-P1.pdf) — 21 core B0/B1 diagrams / 39 pages
- **Preset / profile**: `all_available` + `expanded (digit_length=2)`

> Deterministic rule-based screening indicators by **DataCheck CC** (`https://datacheck.cc`) for independent human verification only; does not constitute a conclusion of error or misconduct.

## Top rule counts

`within_series_digit_reuse` 1217 · `paired_digit_reuse` 543 · `within_series_value_repeat` 251 · `unordered_value_overlap` 178 · `z_score_outlier` 171 · `within_series_decimal_ending` 59 · `digit_distribution_anomaly` 25 · `paired_value_copy` 15 · `unordered_pool_reuse` 15 · `block_value_duplication` 13 · `shifted_sequence` 9 · `local_difference_relation` 8 · `local_ratio_relation` 7 · `pair_linear_relation` 4

## Key Verified Findings (PubPeer Reproduction & Extra Discoveries)

- **PubPeer cross-panel constant scaling & group-label mismatch verified**: In `Figure S6`, all 9 `EcKO+creatine` values (`N24:N32`) equal `Figure S6E` `EcKO` (`K13:K18` and `K20:K22`, omitting `K19 = 238.486`) multiplied by `1.0346958` in order (`max residual < 5e-5`). In `Figure 2` vs `Figure 3`, 10 of 12 `Figure 3E` creatine values (`L21:L25`, `L28:L32`) multiplied by `505.365` match `Figure 2O` `HFMT+creatine` (`AB18:AB22`) and `DFMT+creatine` (`AB24:AB28`), whereas the 6th `D-FMT` value (`Figure 3!L33 = 0.46558`, `× 505.365 = 235.2878`) appears at `Figure 2!AB16` (`235.2877252`) under `ABX+creatine`; `Figure 3!M12:M17 ↔ N28:N33` also exhibits a 6/6 linear relation (`N ≈ 1.0940743 × M + 0.0027952`).
- **Additional DataCheck CC discovery — 62-cell contiguous duplicated float segments & 29× 20-decimal repeats in `Figure 4` (`P0/B0 · RE-001`, Atlas `P3/39` & `P5/39`)**: In `Figure 4!I2:J3161` (`Fig. 4E–F`), `p-value = 0.00000228509312663376` and `Fold_Change = 2.4004` repeat 29 times (`I1121:J2982`), alongside 62-cell (`J1025:J1130`), 58-cell (`J9:J2355`), and 48-cell (`J233:J332`) contiguous duplicated floating-point segments.
- **Additional DataCheck CC discoveries across `Figure S1`, `Figure 1`, and `Figure 6` (`P0/B0`, Atlas `P7/39`, `P11/39`, `P17/39`, `P39/39`)**: Multi-sample exact value collisions and `424/1,269` pool overlap in `Figure S1` (`RE-002`), 7 consecutive compounds sharing `Fold Change = 0.9992691299693625` in `Figure 1!C895:C901` (`RE-003`), **632 consecutive timepoints** locked at `99.87757000000001` in `Figure 6!BU6241:BU6872` (`RE-006`), and shifted/proportional firing sequences in `Figure 6L` (`BI5:BI10 ↔ BJ3:BJ8`, `RE-015`).
