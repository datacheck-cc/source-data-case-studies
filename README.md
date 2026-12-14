# Source Data Verification Excerpts & Pure-BigInt GRIM Reference

[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24524868-blue)](https://doi.org/10.5281/zenodo.24524868)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./grim-reference/LICENSE)

Automated rule-based tabular screening excerpts (`01_TopPriority_B0` and `02_StrongSignal_B1` only) and deterministic exact-decimal GRIM reference package maintained by **[DataCheck (`datacheck.cc`)](https://datacheck.cc)**.

> **Methodology Scope / 方法与边界说明**：Published excerpts are deterministic rule-based screening indicators for independent human verification only; rule flags do not constitute conclusions of error or misconduct. Read-only browser tools perform no file upload or rule inference.

---

## Interactive Web Tools & Documentation / 在线工具与规范入口

- **[科研原始数据投稿前浏览器本地预检工具（Source Data Precheck）](https://datacheck.cc/tools/source-data-precheck)** · **[Browser-Local Excel & CSV Source Data Precheck Tool](https://datacheck.cc/en/tools/source-data-precheck)** (fully browser-local ZIP/XML/CSV inventory, zero file upload, zero IEEE-754 float conversion)
- **[纯 BigInt 精确小数 GRIM 均值一致性在线计算器](https://datacheck.cc/tools/grim-test)** · **[Exact-Decimal Pure-BigInt GRIM & GRIMMER Consistency Calculator](https://datacheck.cc/en/tools/grim-test)**
- **[科研数据证据画布（Evidence Canvas）](https://datacheck.cc/evidence-canvas)** · **[Interactive Source Data Evidence Canvas](https://datacheck.cc/en/evidence-canvas)** · **[免费预检工具与规则总览](https://datacheck.cc/tools)** · **[Tools & Rules Hub](https://datacheck.cc/en/tools)**
- **[Nature 系列公开原始数据核查案例与异常图谱](https://datacheck.cc/source-data-case-studies)** · **[Public Retracted Nature Portfolio Source Data Case Studies](https://datacheck.cc/en/source-data-case-studies)**
- **[科研数据检查完整指南（DataCheck Guide）](https://datacheck.cc/data-check-guide)** · **[Complete Research Data Verification Guide](https://datacheck.cc/en/data-check-guide)** · **[58 条确定性核查规则](https://datacheck.cc/rules)** · **[58-Rule Catalog](https://datacheck.cc/en/rules)**
- **Discipline Guides**: [Journal Source Data Check](https://datacheck.cc/en/journal-source-data-check) · [ELISA & qPCR Check](https://datacheck.cc/en/elisa-qpcr-data-check) · [Clinical Table 1 Check](https://datacheck.cc/en/clinical-table-1-check) · [Formula & Derivation Check](https://datacheck.cc/en/formula-derivation-data-check) · [Chemistry & Materials Data Check](https://datacheck.cc/en/chemistry-materials-data-check)
- **中文专题指南**: [论文数据异常复核](https://datacheck.cc/research-integrity-data-check) · [临床 Table 1 核查](https://datacheck.cc/clinical-table-1-check) · [公式与派生异常核查](https://datacheck.cc/formula-derivation-data-check) · [化学与材料原始数据核查](https://datacheck.cc/chemistry-materials-data-check)

---

## PubPeer Contested Source-Data Cases (2026-12-08 batch)

Independent PubPeer-discussed workbooks screened with DataCheck `all_available + ultrasensitive_v2` (not a retraction set): [`pubpeer_contested_cases_20261208/`](./pubpeer_contested_cases_20261208/).

| ID | Journal | Year | DOI | Findings | Highlighted XLSX | PDF |
| --- | --- | ---: | --- | ---: | --- | --- |
| [CM01](./pubpeer_contested_cases_20261208/CM01_j-cmet-2026-09-023/) | *Cell Metabolism* | 2026 | [10.1016/j.cmet.2026.09.023](https://doi.org/10.1016/j.cmet.2026.09.023) | 1251 | [`Data_S1…highlighted.xlsx`](./pubpeer_contested_cases_20261208/CM01_j-cmet-2026-09-023/Data_S1.DataCheck-highlighted.xlsx) | [`PDF`](./pubpeer_contested_cases_20261208/CM01_j-cmet-2026-09-023/DataCheck-ultrasensitive-report.pdf) |
| [SA01](./pubpeer_contested_cases_20261208/SA01_sciadv-aeb2472/) | *Science Advances* | 2026 | [10.1126/sciadv.aeb2472](https://doi.org/10.1126/sciadv.aeb2472) | 222 | [`aeb2472_table_s5…highlighted.xlsx`](./pubpeer_contested_cases_20261208/SA01_sciadv-aeb2472/aeb2472_table_s5.DataCheck-highlighted.xlsx) | [`PDF`](./pubpeer_contested_cases_20261208/SA01_sciadv-aeb2472/DataCheck-ultrasensitive-report.pdf) |

---

## Pure-BigInt GRIM Reference (`grim-reference/`)

To eliminate IEEE-754 binary floating-point rounding drift in web and Node.js tools (`3.10` trailing-zero loss, `.x5` HALF_UP boundary errors), [`grim-reference/`](./grim-reference/) provides a zero-dependency ES module (`grim.mjs`) locked to **244 golden test vectors** exported directly from DataCheck's Python `Decimal` backend (`grim_grimmer.py`).

Run locally with Node.js (≥ 20):

```sh
cd grim-reference
npm test
```

---

## 20 Retracted Nature Portfolio Source Data Cases (Title, DOI, PMID & Highlighted `.xlsx`)

Full directory & machine-readable index: [`nature20_retracted_cases/`](./nature20_retracted_cases/) · [`metadata.csv`](./nature20_retracted_cases/metadata.csv). Currently **19 / 20** papers have English `.DataCheck-highlighted.xlsx` workbooks (`N18` is a 175-sheet / 201,061-series mega-workbook exceeding the single-node 240s export cap), and **8** papers include **58** co-located P0/P1 PNG excerpts (`26` P0 / `32` P1) in their `p0_p1_pngs/` subfolder.

| ID | Journal | Year | Paper Title | DOI | PMID | Retraction DOI | Highlighted XLSX | P0/P1 PNGs | Findings | Scope |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- | ---: | --- |
| [N01](./nature20_retracted_cases/N01_s41564-025-01985-x/) | *Nature Microbiology* | 2025 | Metabolic remodelling produces fumarate via the aspartate–argininosuccinate shunt in macrophages as an antiviral defence | [10.1038/s41564-025-01985-x](https://doi.org/10.1038/s41564-025-01985-x) | [40251448](https://pubmed.ncbi.nlm.nih.gov/40251448/) | [10.1038/s41564-026-02307-5](https://doi.org/10.1038/s41564-026-02307-5) | [`41564_2025_1985_MOESM4_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N01_s41564-025-01985-x/41564_2025_1985_MOESM4_ESM.DataCheck-highlighted.xlsx) (121 KB) | [4 PNGs (4 P0 / 0 P1)](./nature20_retracted_cases/N01_s41564-025-01985-x/p0_p1_pngs/) | 43 | `rows+columns` |
| [N02](./nature20_retracted_cases/N02_s41589-025-02013-z/) | *Nature Chemical Biology* | 2025 | α-Ketoglutarate dictates AMPK protein synthesis for energy sensing in human cancers | [10.1038/s41589-025-02013-z](https://doi.org/10.1038/s41589-025-02013-z) | [40846998](https://pubmed.ncbi.nlm.nih.gov/40846998/) | [10.1038/s41589-026-02346-3](https://doi.org/10.1038/s41589-026-02346-3) | [`41589_2025_2013_MOESM14_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N02_s41589-025-02013-z/41589_2025_2013_MOESM14_ESM.DataCheck-highlighted.xlsx) (49 KB) | — | 8 | `rows+columns` |
| [N03](./nature20_retracted_cases/N03_s41551-025-01575-6/) | *Nature Biomedical Engineering* | 2026 | Engineered outer membrane vesicles enhance solid tumour CAR-T cell therapy | [10.1038/s41551-025-01575-6](https://doi.org/10.1038/s41551-025-01575-6) | [41501251](https://pubmed.ncbi.nlm.nih.gov/41501251/) | [10.1038/s41551-026-01838-w](https://doi.org/10.1038/s41551-026-01838-w) | [`41551_2025_1575_MOESM3_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N03_s41551-025-01575-6/41551_2025_1575_MOESM3_ESM.DataCheck-highlighted.xlsx) (321 KB) | [7 PNGs (0 P0 / 7 P1)](./nature20_retracted_cases/N03_s41551-025-01575-6/p0_p1_pngs/) | 184 | `rows+columns` |
| [N04](./nature20_retracted_cases/N04_s41586-024-08248-5/) | *Nature* | 2024 | Human HDAC6 senses valine abundancy to regulate DNA damage | [10.1038/s41586-024-08248-5](https://doi.org/10.1038/s41586-024-08248-5) | [39567688](https://pubmed.ncbi.nlm.nih.gov/39567688/) | [10.1038/s41586-026-10942-5](https://doi.org/10.1038/s41586-026-10942-5) | [`41586_2024_8248_MOESM17_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N04_s41586-024-08248-5/41586_2024_8248_MOESM17_ESM.DataCheck-highlighted.xlsx) (357 KB) | [12 PNGs (3 P0 / 9 P1)](./nature20_retracted_cases/N04_s41586-024-08248-5/p0_p1_pngs/) | 890 | `rows+columns` |
| [N05](./nature20_retracted_cases/N05_s43018-023-00715-8/) | *Nature Cancer* | 2024 | Targeted activation of ferroptosis in colorectal cancer via LGR4 targeting overcomes acquired drug resistance | [10.1038/s43018-023-00715-8](https://doi.org/10.1038/s43018-023-00715-8) | [38291304](https://pubmed.ncbi.nlm.nih.gov/38291304/) | [10.1038/s43018-026-01224-0](https://doi.org/10.1038/s43018-026-01224-0) | [`43018_2023_715_MOESM6_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N05_s43018-023-00715-8/43018_2023_715_MOESM6_ESM.DataCheck-highlighted.xlsx) (362 KB) | [26 PNGs (16 P0 / 10 P1)](./nature20_retracted_cases/N05_s43018-023-00715-8/p0_p1_pngs/) | 101 | `rows+columns` |
| [N06](./nature20_retracted_cases/N06_s41556-024-01527-3/) | *Nature Cell Biology* | 2024 | Mitochondrial mechanotransduction through MIEF1 coordinates the nuclear response to forces | [10.1038/s41556-024-01527-3](https://doi.org/10.1038/s41556-024-01527-3) | [39433949](https://pubmed.ncbi.nlm.nih.gov/39433949/) | [10.1038/s41556-025-01734-6](https://doi.org/10.1038/s41556-025-01734-6) | [`41556_2024_1527_MOESM8_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N06_s41556-024-01527-3/41556_2024_1527_MOESM8_ESM.DataCheck-highlighted.xlsx) (57 KB) | [2 PNGs (2 P0 / 0 P1)](./nature20_retracted_cases/N06_s41556-024-01527-3/p0_p1_pngs/) | 9 | `rows+columns` |
| [N07](./nature20_retracted_cases/N07_s41556-020-0522-z/) | *Nature Cell Biology* | 2020 | Chromosomal translocation-derived aberrant Rab22a drives metastasis of osteosarcoma | [10.1038/s41556-020-0522-z](https://doi.org/10.1038/s41556-020-0522-z) | [32483387](https://pubmed.ncbi.nlm.nih.gov/32483387/) | [10.1038/s41556-026-02090-9](https://doi.org/10.1038/s41556-026-02090-9) | [`41556_2020_522_MOESM28_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N07_s41556-020-0522-z/41556_2020_522_MOESM28_ESM.DataCheck-highlighted.xlsx) (77 KB) | — | 21 | `rows+columns` |
| [N08](./nature20_retracted_cases/N08_s42255-022-00671-0/) | *Nature Metabolism* | 2022 | Brown adipose tissue-derived Nrg4 alleviates endothelial inflammation and atherosclerosis in male mice | [10.1038/s42255-022-00671-0](https://doi.org/10.1038/s42255-022-00671-0) | [36400933](https://pubmed.ncbi.nlm.nih.gov/36400933/) | [10.1038/s42255-025-01344-4](https://doi.org/10.1038/s42255-025-01344-4) | [`42255_2022_671_MOESM18_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N08_s42255-022-00671-0/42255_2022_671_MOESM18_ESM.DataCheck-highlighted.xlsx) (61 KB) | [3 PNGs (0 P0 / 3 P1)](./nature20_retracted_cases/N08_s42255-022-00671-0/p0_p1_pngs/) | 9 | `rows+columns` |
| [N09](./nature20_retracted_cases/N09_s41586-023-05771-9/) | *Nature* | 2023 | Antibodies against endogenous retroviruses promote lung cancer immunotherapy | [10.1038/s41586-023-05771-9](https://doi.org/10.1038/s41586-023-05771-9) | [37046094](https://pubmed.ncbi.nlm.nih.gov/37046094/) | [10.1038/s41586-026-10104-7](https://doi.org/10.1038/s41586-026-10104-7) | [`41586_2023_5771_MOESM7_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N09_s41586-023-05771-9/41586_2023_5771_MOESM7_ESM.DataCheck-highlighted.xlsx) (44 KB) | [1 PNGs (0 P0 / 1 P1)](./nature20_retracted_cases/N09_s41586-023-05771-9/p0_p1_pngs/) | 3 | `rows+columns` |
| [N10](./nature20_retracted_cases/N10_s41586-020-03074-x/) | *Nature* | 2020 | IspH inhibitors kill Gram-negative bacteria and mobilize immune clearance | [10.1038/s41586-020-03074-x](https://doi.org/10.1038/s41586-020-03074-x) | [33361818](https://pubmed.ncbi.nlm.nih.gov/33361818/) | [10.1038/s41586-021-03961-x](https://doi.org/10.1038/s41586-021-03961-x) | [`41586_2020_3074_MOESM10_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N10_s41586-020-03074-x/41586_2020_3074_MOESM10_ESM.DataCheck-highlighted.xlsx) (498 KB) | — | 267 | `rows+columns` |
| [N11](./nature20_retracted_cases/N11_s41586-018-0448-9/) | *Nature* | 2018 | Parkin and PINK1 mitigate STING-induced inflammation | [10.1038/s41586-018-0448-9](https://doi.org/10.1038/s41586-018-0448-9) | [30135585](https://pubmed.ncbi.nlm.nih.gov/30135585/) | [10.1038/s41586-025-09346-8](https://doi.org/10.1038/s41586-025-09346-8) | [`41586_2018_448_MOESM8_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N11_s41586-018-0448-9/41586_2018_448_MOESM8_ESM.DataCheck-highlighted.xlsx) (58 KB) | [3 PNGs (1 P0 / 2 P1)](./nature20_retracted_cases/N11_s41586-018-0448-9/p0_p1_pngs/) | 7 | `rows+columns` |
| [N12](./nature20_retracted_cases/N12_s41593-020-0628-4/) | *Nature Neuroscience* | 2020 | Tumor necrosis factor overcomes immune evasion in p53-mutant medulloblastoma | [10.1038/s41593-020-0628-4](https://doi.org/10.1038/s41593-020-0628-4) | [32424282](https://pubmed.ncbi.nlm.nih.gov/32424282/) | [10.1038/s41593-021-00994-3](https://doi.org/10.1038/s41593-021-00994-3) | [`41593_2020_628_MOESM14_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N12_s41593-020-0628-4/41593_2020_628_MOESM14_ESM.DataCheck-highlighted.xlsx) (20 KB) | — | 0 | `rows+columns` |
| [N13](./nature20_retracted_cases/N13_s41467-026-69695-4/) | *Nature Communications* | 2026 | Combination of PARP and KRASG12D inhibitors enhances therapeutic efficacy by exploiting vulnerabilities in PDAC | [10.1038/s41467-026-69695-4](https://doi.org/10.1038/s41467-026-69695-4) | [41735281](https://pubmed.ncbi.nlm.nih.gov/41735281/) | [10.1038/s41467-026-80283-4](https://doi.org/10.1038/s41467-026-80283-4) | [`41467_2026_69695_MOESM7_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N13_s41467-026-69695-4/41467_2026_69695_MOESM7_ESM.DataCheck-highlighted.xlsx) (5,850 KB) | — | 6774 | `columns_only` |
| [N14](./nature20_retracted_cases/N14_s41467-023-38842-6/) | *Nature Communications* | 2023 | Senescent immune cells accumulation promotes brown adipose tissue dysfunction during aging | [10.1038/s41467-023-38842-6](https://doi.org/10.1038/s41467-023-38842-6) | [37268694](https://pubmed.ncbi.nlm.nih.gov/37268694/) | [10.1038/s41467-026-79227-9](https://doi.org/10.1038/s41467-026-79227-9) | [`41467_2023_38842_MOESM3_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N14_s41467-023-38842-6/41467_2023_38842_MOESM3_ESM.DataCheck-highlighted.xlsx) (1,540 KB) | — | 101 | `rows+columns` |
| [N15](./nature20_retracted_cases/N15_s41467-022-28509-z/) | *Nature Communications* | 2022 | Re-engineered BCG overexpressing cyclic di-AMP augments trained immunity and exhibits improved efficacy against bladder cancer | [10.1038/s41467-022-28509-z](https://doi.org/10.1038/s41467-022-28509-z) | [35169141](https://pubmed.ncbi.nlm.nih.gov/35169141/) | [10.1038/s41467-026-70972-5](https://doi.org/10.1038/s41467-026-70972-5) | [`41467_2022_28509_MOESM4_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N15_s41467-022-28509-z/41467_2022_28509_MOESM4_ESM.DataCheck-highlighted.xlsx) (420 KB) | — | 236 | `rows+columns` |
| [N16](./nature20_retracted_cases/N16_s41467-022-29191-x/) | *Nature Communications* | 2022 | Aged bone matrix-derived extracellular vesicles as a messenger for calcification paradox | [10.1038/s41467-022-29191-x](https://doi.org/10.1038/s41467-022-29191-x) | [35304471](https://pubmed.ncbi.nlm.nih.gov/35304471/) | [10.1038/s41467-026-77218-4](https://doi.org/10.1038/s41467-026-77218-4) | [`41467_2022_29191_MOESM6_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N16_s41467-022-29191-x/41467_2022_29191_MOESM6_ESM.DataCheck-highlighted.xlsx) (481 KB) | — | 37 | `rows+columns` |
| [N17](./nature20_retracted_cases/N17_s41467-023-37096-6/) | *Nature Communications* | 2023 | Polymerase θ inhibition activates the cGAS-STING pathway and cooperates with immune checkpoint blockade in models of BRCA-deficient cancer | [10.1038/s41467-023-37096-6](https://doi.org/10.1038/s41467-023-37096-6) | [36914658](https://pubmed.ncbi.nlm.nih.gov/36914658/) | [10.1038/s41467-023-43803-0](https://doi.org/10.1038/s41467-023-43803-0) | [`41467_2023_37096_MOESM4_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N17_s41467-023-37096-6/41467_2023_37096_MOESM4_ESM.DataCheck-highlighted.xlsx) (3,853 KB) | — | 289 | `rows+columns` |
| [N18](./nature20_retracted_cases/N18_s41467-024-50838-4/) | *Nature Communications* | 2024 | Significantly enhanced critical current density and pinning force in nanostructured, (RE)BCO-based, coated conductor | [10.1038/s41467-024-50838-4](https://doi.org/10.1038/s41467-024-50838-4) | [39112500](https://pubmed.ncbi.nlm.nih.gov/39112500/) | [10.1038/s41467-024-53580-z](https://doi.org/10.1038/s41467-024-53580-z) | Pending (`exceeds_single_node_time_cap`) | — | — | `columns_only_timeout` |
| [N19](./nature20_retracted_cases/N19_s41467-026-71553-2/) | *Nature Communications* | 2026 | Increased WNT10B/FOXO6 signaling promotes cell fate transition in renal tubular cells to aggravate renal inflammation and fibrosis | [10.1038/s41467-026-71553-2](https://doi.org/10.1038/s41467-026-71553-2) | [41963348](https://pubmed.ncbi.nlm.nih.gov/41963348/) | [10.1038/s41467-026-77214-8](https://doi.org/10.1038/s41467-026-77214-8) | [`41467_2026_71553_MOESM4_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N19_s41467-026-71553-2/41467_2026_71553_MOESM4_ESM.DataCheck-highlighted.xlsx) (9,383 KB) | — | 236 | `rows+columns` |
| [N20](./nature20_retracted_cases/N20_s41467-020-17310-5/) | *Nature Communications* | 2020 | Ornithine-A urea cycle metabolite enhances autophagy and controls Mycobacterium tuberculosis infection | [10.1038/s41467-020-17310-5](https://doi.org/10.1038/s41467-020-17310-5) | [32669568](https://pubmed.ncbi.nlm.nih.gov/32669568/) | [10.1038/s41467-022-33608-y](https://doi.org/10.1038/s41467-022-33608-y) | [`41467_2020_17310_MOESM3_ESM.DataCheck-highlighted.xlsx`](./nature20_retracted_cases/N20_s41467-020-17310-5/41467_2020_17310_MOESM3_ESM.DataCheck-highlighted.xlsx) (424 KB) | — | 500 | `rows+columns` |

---

## Citation / 参考引用

**APA**:
DataCheck (2026). *DataCheck Source Data Verification Excerpts & Pure-BigInt GRIM Reference*. Zenodo / GitHub. https://doi.org/10.5281/zenodo.24524868 · https://datacheck.cc

**BibTeX**:
```bibtex
@misc{datacheck_2026_source_data_case_studies,
  author = {{DataCheck (datacheck.cc)}},
  title = {DataCheck Source Data Verification Excerpts \& Pure-BigInt GRIM Reference},
  year = {2026},
  doi = {10.5281/zenodo.24524868},
  url = {https://github.com/datacheck-cc/source-data-case-studies}
}
```
