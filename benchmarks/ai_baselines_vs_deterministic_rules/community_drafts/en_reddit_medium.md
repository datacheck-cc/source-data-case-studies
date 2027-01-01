# We Benchmarked Ad-Hoc AI Python Scripts vs. 34 Deterministic Rules on 19 Retracted *Nature* Source Data Workbooks — Here Is What Exact Scripts Miss

A lot of researchers now drop their Source Data `.xlsx` into ChatGPT / Claude / DeepSeek—or ask Code Interpreter to run a quick Python duplicate check—before journal submission. When the LLM replies *"no obvious duplicates found"*, it feels reassuring.

To test whether that reassurance holds up on real-world spreadsheets, we built a **zero-dependency, 2-second reproducible Python benchmark** across **19 publicly archived retracted *Nature*-portfolio Source Data workbooks** (18 with deterministic findings + 1 clean zero-finding control, `N12`).

**Important neutrality note**: We deliberately did *not* benchmark or bash commercial LLM brands via anecdotal chat screenshots. Instead, we tested the exact algorithmic baselines LLMs generate (plus raw multi-sheet CSV token budgets) directly against original journal sheets—so anyone can clone the repo and verify every single number offline.

---

### The Numbers (19 Exported *Nature*-Portfolio Retracted Workbooks)

1. **Baseline 1 (`pandas`-style `df.duplicated()` per sheet)** — the default snippet generated for *"check my Excel for duplicate data"*:
   - Returned **0 findings on 13 / 18 (72.2%)** positive retracted workbooks.
   - Raised **29 false-positive duplicate rows** on the clean negative control (`N12`, *Nature Neuroscience* 2020, where DataCheck reports `0` findings).
2. **Baseline 2 (Cross-sheet exact identical numeric columns)**:
   - Returned **0 findings on 10 / 18 (55.6%)** positive workbooks, and **0 cross-sheet hits on 13 / 18 (72.2%)**—missing workbooks with 104 (`N03`), 29 (`N14`), and 183 (`N17`) cross-sheet findings.
3. **Baseline 3 (Broadened unfiltered shared-value pairs, ≥ 3 shared numbers, no domain noise control)**:
   - Exploded into **2,906 column-pair alerts on 87-sheet `N17`** (**10.1×** DataCheck's deduplicated 289 findings), **626 alerts on `N03`** (3.4×), and hit the naive quadratic cap on **`N13`** (105,593 numeric cells; **~148K CSV tokens**).

---

### 6 Canonical Retracted-Paper Anomalies (Ad-Hoc Exact Scripts: 0 / 6 vs. Deterministic Rules: 6 / 6)

Real Source Data anomalies rarely look like verbatim duplicated rows:

1. **Cross-sheet "change-prefix, keep 8-digit decimal tail" (`N14`, *Nature Communications* 2023)**:
   - `Figure 5d (C24:L24)` ↔ `sp Figure 6g (C21:L21)`: `0.808902488` vs. `0.908902488` (`Δ +0.1`), `14.70300997` vs. `6.70300997` (`Δ −8`) — **28 cross-sheet pairs**. Exact matchers see nothing because no two cells are equal.
2. **Exact constant-offset translation (`N08`, *Nature Metabolism* 2022)**:
   - `Sheet1 B49:B54` ↔ `E49:E54`: `769.74` vs. `674.74`, `815.69` vs. `720.69`, `760.02` vs. `665.02` (**exact `Δ = −95.00`**). Zero value overlap.
3. **Cross-sheet 1-row cyclic shift (`N05`, *Nature Cancer* 2024)**:
   - `Fig. 2d (F4:F13)` ↔ `Fig. 2e (F4:F13)`: 10 values shifted down by 1 row with `2d!F4` wrapping to `2e!F13`.
4. **Cross-genotype shifted block reuse (`N11`, *Nature* 2018)**:
   - `Figure 3c`: `K9:M9` (`Parkin⁻/⁻ pre-run`) ↔ `B10:D10` (`WT Post-run`): `119.5833, 209.375, 284.2857` shifted 9 columns & 1 row inside a multi-header matrix.
5. **Multi-axis structural reuse (`N04`, *Nature* 2024)**:
   - `Source Data ED Fig.10`: 890 findings across 12 deterministic rule families (local constant differences, row-to-column overlaps, shifted sequences)—**0 hits** from both `B1` and `B2`.
6. **Order-independent & numeric fragment reuse (`N01`, *Nature Microbiology* 2025)**:
   - `Figure 1`: 43 findings across 6 rule families—**0 hits** from both `B1` and `B2`.

Across all 19 workbooks, the most common real-world signatures were **high-precision reuse (16/19)**, **order-independent / document-wide number-pool overlap (14/19)**, **decimal-tail & numeric fragment reuse (11/19)**, **shifted sequences (8/19)**, **local constant differences / proportional vectors (7/19)**, **identical-after-rounding display masking (6/19)**, and **tolerance-based linear relations (5/19)**.

---

### The Clean Division of Labor: Deterministic First, Masked AI Second

This isn't anti-AI—it's about putting deterministic math before probabilistic language models:
1. Run **zero-upload browser-local prechecks** (hidden sheets/rows/formulas + exact Pure-BigInt GRIM checks) and **orthogonal deterministic rules** across the whole multi-sheet workbook so every candidate finding is reproducible and anchored to exact `Sheet!Cell` raw values.
2. Verify flagged cells against raw instrument files and lab notebooks (flags are screening signals, never proof of misconduct).
3. Use AI *after* coordinates are verified—for prose editing, methods clarifications, or strictly masked review that never exposes your raw unpublished workbook.

---

### Reproduce Locally in 2 Seconds (Python 3 Stdlib Only)

```bash
git clone https://github.com/datacheck-cc/source-data-case-studies.git
cd source-data-case-studies
python3 benchmarks/ai_baselines_vs_deterministic_rules/run_benchmark.py
```

- Full benchmark report & CSV/JSON outputs: `https://github.com/datacheck-cc/source-data-case-studies/tree/main/benchmarks/ai_baselines_vs_deterministic_rules`
- Deep-dive guide (7 structural problems of AI spreadsheet auditing): `https://datacheck.cc/en/deterministic-vs-ai-data-check?src=reddit`
- Free browser-local Source Data Precheck & Pure-BigInt GRIM tools: `https://datacheck.cc/en/tools?src=reddit`
- Thesis & Dissertation Pre-Submission Source Data Checklist: `https://datacheck.cc/en/thesis-source-data-check?src=reddit`
