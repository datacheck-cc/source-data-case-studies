# Reproducible Benchmark: Ad-Hoc AI / Python Scripts vs. Deterministic Rules on 19 Retracted *Nature*-Portfolio Source Data Workbooks

[![Reproducible](https://img.shields.io/badge/Dependencies-Python%203%20stdlib%20only-brightgreen)](#how-to-reproduce-in-2-seconds)
[![DataCheck CC](https://img.shields.io/badge/Methodology-34%20Deterministic%20Rules%20%2891%20Modes%29-0f3d2e)](https://datacheck.cc/en/deterministic-vs-ai-data-check?src=github)
[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24524868-blue)](https://doi.org/10.5281/zenodo.24524868)

> **TL;DR — Why general-purpose AI chat and ad-hoc LLM-generated Python scripts silently miss real Source Data anomalies:**
> Across **19 exported retracted *Nature*-portfolio Source Data workbooks** (`nature20_retracted_cases/`, 18 positive workbooks + 1 zero-finding control `N12`), a standard `df.duplicated()` row-check script (**Baseline 1**) returns **0 findings on 13 / 18 (72.2%)** positive retracted workbooks while raising **29 false-positive rows** on clean control `N12`. A cross-sheet exact column matcher (**Baseline 2**) returns **0 cross-sheet hits on 13 / 18 (72.2%)** positive workbooks. Both catch **0 / 6** canonical transformed anomalies (decimal-tail reuse, constant offsets, cyclic cross-sheet shifts, shifted cross-genotype blocks, local constant differences, and numeric fragment reuse), whereas **DataCheck CC's 34 deterministic orthogonal rules (91 modes)** catch **6 / 6** with exact `Sheet!Cell` provenance. Relaxing an ad-hoc script into an unfiltered shared-value scan (**Baseline 3**) explodes into **2,906 alerts on `N17`** (10.1× DataCheck's deduplicated 289 findings) and hits quadratic timeouts on `N13` (105,593 numeric cells; ~148K tokens).

*中文导读：本基准完全开源、零第三方依赖（仅需 Python 3 标准库），直接读取本仓库 `nature20_retracted_cases/` 下的 19 份公开撤稿 Nature 系列论文原表，实测对比“典型 AI 临时生成的 3 类 Python 核查脚本 + 大模型上下文 Token 规模”与“DataCheck CC 确定性规则引擎”的检出率、漏检盲区与误报膨胀。详见官网完整指南：[用 AI 检查论文原始数据靠谱吗？7 大问题与规则对比](https://datacheck.cc/deterministic-vs-ai-data-check?src=github)。*

---

## Methodology & Neutrality Boundary

- **No vendor rankings**: Consistent with [DataCheck CC's methodology boundary](https://datacheck.cc/en/deterministic-vs-ai-data-check?src=github), this benchmark does **not** grade or rank proprietary commercial AI chat brands. Instead, it measures **objective, deterministic properties** that anyone can reproduce offline:
  1. **Raw workbook scale & token footprint** (sheet count, numeric cell count, raw CSV token estimate `chars / 4`) explaining why multi-sheet Source Data forces context truncation or chunking in chat workflows.
  2. **Three canonical ad-hoc AI/Code-Interpreter Python script baselines** executed directly on the original journal worksheets inside `nature20_retracted_cases/` (excluding DataCheck's appended `Report Overview` and `Hit NN ...` tabs):
     - **Baseline 1 (`B1`, `df.duplicated()` per sheet)**: Exact duplicate numeric rows within each worksheet—the most common snippet generated when prompting an LLM to *"check my Excel file for duplicate data"*.
     - **Baseline 2 (`B2`, Cross-sheet exact column match)**: Exact value-for-value identical numeric columns (length ≥ 4, ≥ 2 distinct values) compared across all sheets.
     - **Baseline 3 (`B3`, Unfiltered shared-value pair scan)**: Broadened ad-hoc script flagging any column pair sharing ≥ 3 numeric values without domain noise control (integer-noise filtering, header-semantics awareness, or specificity deduplication).
  3. **DataCheck CC deterministic rule output** (`Report Overview` retained findings, cross-sheet findings, and triggered rule families recorded in each archived workbook).
- **Screening indicator disclaimer**: Rule flags highlight verifiable numerical relationships for independent human review against lab notebooks and raw instrument files; they do not constitute determinations of error or misconduct.

---

## Headline Findings (19 Exported Retracted *Nature*-Portfolio Workbooks)

| Metric | Baseline 1 (`df.duplicated()`) | Baseline 2 (Exact Column Match) | Baseline 3 (Unfiltered Shared Values) | DataCheck CC (Deterministic Rules) |
|---|---:|---:|---:|---:|
| **Positive retracted workbooks completely missed (`0` hits)** | **13 / 18 (72.2%)** | **10 / 18 (55.6%)** | 0 / 18 (noise-driven) | **0 / 18** |
| **Positive workbooks with `0` cross-sheet hits** | 18 / 18 (single-sheet only) | **13 / 18 (72.2%)** | Noise-flooded | Captures cross-sheet hits on all multi-sheet positives (e.g., `N03`: 104, `N14`: 29, `N17`: 183, `N20`: 185) |
| **6 Canonical Transformed Anomalies Caught** | **0 / 6** | **0 / 6** | Buried in false positives | **6 / 6** (exact `Sheet!Cell` provenance) |
| **Clean Control `N12` (*Nature Neuroscience* 2020) Alerts** | **29 false-positive rows** | 0 | 1 false positive | **0** |
| **False-Positive Explosion on 87-sheet `N17`** | 181 rows | 46 cols | **2,906 col-pair alerts (10.1×)** | **289** deduplicated findings |
| **Behavior on 105K-cell `N13` (~148K CSV tokens)** | 1 row | 1 cross-sheet col | **Exceeded naive `O(C²)` cap** | Completed (**6,774** findings, 19 rule families) |

---

## 6 Canonical Retracted-Paper Anomalies: Why Ad-Hoc AI Scripts Miss Them

| Case | Journal & Year | Deterministic Rule Family | Exact Verified Coordinates & Raw Values | B1 (`df.duplicated`) | B2 (Exact Col) | DataCheck | Why General-Purpose AI / Ad-Hoc Scripts Miss It |
|---|---|---|---|:-:|:-:|:-:|---|
| **N14** | *Nature Communications* (2023) | `cross_scope_decimal_tail_reuse` | `Figure 5d (C24:L24)` ↔ `sp Figure 6g (C21:L21)`: `0.808902488` ↔ `0.908902488` (`Δ +0.1`), `14.70300997` ↔ `6.70300997` (`Δ −8`) — **28 cross-sheet pairs** | Missed | Missed | **Caught** | Values are neither equal nor proportional; exact matching and general prompts never compare shared 8-digit decimal tails across 13 sheets. |
| **N08** | *Nature Metabolism* (2022) | `Constant difference` / `Local constant-difference` | `Sheet1 B49:B54` ↔ `E49:E54`: `769.74` ↔ `674.74`, `815.69` ↔ `720.69`, `760.02` ↔ `665.02` (**exact `Δ = −95.00`**) | Missed | Missed | **Caught** | Zero shared values between the two columns; an ad-hoc script only checks constant offsets if the user already suspects one and writes a pairwise-difference solver. |
| **N05** | *Nature Cancer* (2024) | `Shifted sequence reuse` | `Fig. 2d (F4:F13)` ↔ `Fig. 2e (F4:F13)`: `1.29, 3.33, 1.14, 3.04, 2.34, 0.903` shifted by 1 row with `2d!F4` wrapping to `2e!F13` | Missed | Missed | **Caught** | Multi-sheet cyclic 1-row shifts break row-aligned comparison; LLMs frequently truncate multi-tab spreadsheets during chat inspection. |
| **N11** | *Nature* (2018) | `Shifted sequence reuse` / `High-precision duplication` | `Figure 3c`: `K9:M9` (`Parkin⁻/⁻ pre-run`) ↔ `B10:D10` (`WT Post-run`): `119.5833, 209.375, 284.2857` | Missed | Missed | **Caught** | Non-aligned 3-cell horizontal blocks shifted by 9 columns and 1 row inside multi-header matrices evade row/column equality checks. |
| **N04** | *Nature* (2024) | `Local constant-difference` / `Row-to-column overlap` / `Shifted sequence` | `Source Data ED Fig.10` (**890 findings across 12 rule families**, 4,258 numeric cells) | Missed (`0`) | Missed (`0`) | **Caught** | Combines row-to-column transposition, shifted fragments, and local offsets across ~22K tokens—0 hits from both `B1` and `B2`. |
| **N01** | *Nature Microbiology* (2025) | `Order-independent value` / `Numeric fragment reuse` / `Concentrated two-digit decimal` | `Figure 1` (**43 findings across 6 rule families**, 4 P0 excerpts) | Missed (`0`) | Missed (`0`) | **Caught** | Reordered pools and partial numeric fragment reuse produce zero exact row or column duplicates. |

---

## Most Frequently Triggered Deterministic Rule Families Across the 19 Exported Cases

Why a single "duplicate check" is never enough—real retracted *Nature* Source Data workbooks trigger **non-identical mathematical relationships** far more often than whole-row copies:

- **16 / 19 (84.2%)**: High-precision duplication (≥ 3-decimal reuse)
- **14 / 19 (73.7%)**: Order-independent value overlap & Document-wide number-pool reuse
- **11 / 19 (57.9%)**: Long decimal-tail reuse & Numeric fragment reuse within series
- **8 / 19 (42.1%)**: Shifted sequence reuse & Concentrated consecutive fractional digits
- **7 / 19 (36.8%)**: Local constant-difference, Local ratio-vector reuse & Local proportional-vector reuse
- **6 / 19 (31.6%)**: Identical after rounding (Excel display-layer masking) & Numeric substring reuse
- **5 / 19 (26.3%)**: Tolerance-based linear relations (approximate affine derivations)

---

## Full 19-Workbook Reproducible Results Table

Generated directly by [`run_benchmark.py`](./run_benchmark.py) (also saved in [`results.csv`](./results.csv) and [`results.json`](./results.json)):

| Case | Journal (Year) | Orig Sheets | Numeric Cells | Est. CSV Tokens | DataCheck Findings (Cross-Sheet / Rule Families) | B1 `df.duplicated()` | B2 Exact Cols (Cross-Sheet) | B3 Unfiltered Col Pairs |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| N01 | *Nature Microbiology* (2025) | 1 | 563 | 2,527 | **43** (0 / 6) | 0 | 0 (0) | 6 |
| N02 | *Nature Chemical Biology* (2025) | 1 | 288 | 596 | **8** (0 / 4) | 0 | 0 (0) | 7 |
| N03 | *Nature Biomedical Engineering* (2026) | 11 | 4,309 | 8,142 | **184** (104 / 16) | 0 | 0 (0) | **626** |
| N04 | *Nature* (2024) | 1 | 4,258 | 22,244 | **890** (0 / 12) | 0 | 0 (0) | 367 |
| N05 | *Nature Cancer* (2024) | 6 | 2,558 | 10,698 | **101** (3 / 17) | 0 | 1 (0) | 8 |
| N06 | *Nature Cell Biology* (2024) | 1 | 820 | 2,417 | **9** (0 / 3) | 0 | 0 (0) | 1 |
| N07 | *Nature Cell Biology* (2020) | 1 | 438 | 6,101 | **21** (0 / 7) | 70 | 0 (0) | 20 |
| N08 | *Nature Metabolism* (2022) | 1 | 582 | 1,190 | **9** (0 / 7) | 0 | 0 (0) | 36 |
| N09 | *Nature* (2023) | 7 | 685 | 1,916 | **3** (0 / 3) | 0 | 0 (0) | 1 |
| N10 | *Nature* (2020) | 4 | 5,326 | 26,302 | **267** (0 / 19) | 0 | 4 (0) | 46 |
| N11 | *Nature* (2018) | 6 | 297 | 787 | **7** (0 / 3) | 0 | 1 (0) | 2 |
| **N12** *(Control)* | *Nature Neuroscience* (2020) | 4 | 226 | 304 | **0** (0 / 0) | **29 (FP)** | 0 (0) | 1 (FP) |
| N13 | *Nature Communications* (2026) | 23 | 105,593 | **148,349** | **6,774** (4,161 / 19) | 1 | 14 (1) | **Timeout Cap** |
| N14 | *Nature Communications* (2023) | 13 | 2,613 | 8,766 | **101** (29 / 12) | 0 | 0 (0) | 76 |
| N15 | *Nature Communications* (2022) | 61 | 3,394 | 13,546 | **236** (42 / 16) | 0 | 1 (1) | 49 |
| N16 | *Nature Communications* (2022) | 23 | 3,319 | 9,432 | **37** (4 / 8) | 5 | 0 (0) | **167** |
| N17 | *Nature Communications* (2023) | 87 | 6,247 | 16,991 | **289** (183 / 18) | 181 | 46 (9) | **2,906** |
| N19 | *Nature Communications* (2026) | 18 | 8,168 | **52,023** | **236** (42 / 16) | 0 | 6 (4) | 41 |
| N20 | *Nature Communications* (2020) | 17 | 4,676 | 20,593 | **500** (185 / 13) | 7 | 27 (3) | 333 |

*(Note: `N18` is a 25-sheet / 456,238-numeric-cell / ~1.26M-CSV-token workbook recorded as `exceeds_single_node_time_cap` in `metadata.csv` and is excluded from the 19-workbook exported table.)*

---

## Recommended Workflow: Deterministic Rules First, Masked AI Only After Verification

This benchmark does **not** argue that AI has no role in research—it shows where the trust boundary belongs:

1. **Step 1 — Deterministic Scan First (Zero LLM Calls)**: Run browser-local [Source Data Structure Precheck](https://datacheck.cc/en/tools/source-data-precheck?src=github) and [Pure-BigInt GRIM Calculator](https://datacheck.cc/en/tools/grim-test?src=github), then run DataCheck CC's **34 orthogonal deterministic rules (91 modes)** across the full multi-sheet workbook to obtain reproducible, zero-hallucination `Sheet!Cell` coordinates and highlighted XLSX / HTML / PDF reports.
2. **Step 2 — Human Verification Against Raw Lab Records**: Confirm whether flagged patterns stem from legitimate shared controls, instrument precision limits, or copy/paste mistakes.
3. **Step 3 — Optional Masked AI Review (L1 / L2 Only)**: Only after coordinates are locked, optionally enable DataCheck CC's opt-in masked review (`L1`: structure & coordinates only; `L2`: up to 5 matched cell pairs, never forwarding the raw unpublished workbook) or use AI to draft rebuttal/methods wording.

---

## How to Reproduce in 2 Seconds

```bash
git clone https://github.com/datacheck-cc/source-data-case-studies.git
cd source-data-case-studies
python3 benchmarks/ai_baselines_vs_deterministic_rules/run_benchmark.py
```

No `pip install` or API keys required. Outputs deterministic [`results.json`](./results.json) and [`results.csv`](./results.csv).

## Related Resources

- [Deterministic Rules vs. General-Purpose AI (English Guide)](https://datacheck.cc/en/deterministic-vs-ai-data-check?src=github)
- [用 AI 检查论文原始数据靠谱吗？7 大问题与规则对比（中文指南）](https://datacheck.cc/deterministic-vs-ai-data-check?src=github)
- [DataCheck CC 34 Orthogonal Rules (91 Modes) Catalog](https://datacheck.cc/en/rules?src=github)
- [Thesis & Dissertation Pre-Submission Source Data Checklist](https://datacheck.cc/en/thesis-source-data-check?src=github) · [硕博学位论文盲审前源数据自查清单](https://datacheck.cc/thesis-source-data-check?src=github)
- [Full Retracted *Nature*-Portfolio Case Archive (`nature20_retracted_cases/`)](../../nature20_retracted_cases/README.md)
