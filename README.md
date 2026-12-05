# Source Data Verification Excerpts & Pure-BigInt GRIM Reference

[![DOI](https://img.shields.io/badge/Zenodo-10.5281%2Fzenodo.24524868-blue)](https://doi.org/10.5281/zenodo.24524868)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./grim-reference/LICENSE)

Automated rule-based tabular screening excerpts (`01_TopPriority_B0` and `02_StrongSignal_B1` only) and deterministic exact-decimal GRIM reference package maintained by **[DataCheck (`datacheck.cc`)](https://datacheck.cc)**.

> **Methodology Scope / 方法与边界说明**：Published excerpts are deterministic rule-based screening indicators for independent human verification only; rule flags do not constitute conclusions of error or misconduct. Read-only browser tools perform no file upload or rule inference.

---

## Interactive Web Tools & Documentation / 在线工具与规范入口

- **Source Data Precheck (Local Read-Only Workbook Inspector)**:
  - 中文：[https://datacheck.cc/tools/source-data-precheck](https://datacheck.cc/tools/source-data-precheck) (`100%` browser-local ZIP/XML/CSV inventory, zero upload, zero float conversion)
  - English: [https://datacheck.cc/en/tools/source-data-precheck](https://datacheck.cc/en/tools/source-data-precheck)
- **Pure-BigInt GRIM Consistency Calculator**:
  - 中文：[https://datacheck.cc/tools/grim-test](https://datacheck.cc/tools/grim-test)
  - English: [https://datacheck.cc/en/tools/grim-test](https://datacheck.cc/en/tools/grim-test)
- **Full 58-Rule Deterministic Catalog & Case Study Guides**:
  - Case Studies: [https://datacheck.cc/source-data-case-studies](https://datacheck.cc/source-data-case-studies) · [English](https://datacheck.cc/en/source-data-case-studies)
  - Rule Reference: [https://datacheck.cc/rules](https://datacheck.cc/rules) · [English](https://datacheck.cc/en/rules)

---

## Pure-BigInt GRIM Reference (`grim-reference/`)

To eliminate IEEE-754 binary floating-point rounding drift in web and Node.js tools (`3.10` trailing-zero loss, `.x5` HALF_UP boundary errors), [`grim-reference/`](./grim-reference/) provides a zero-dependency ES module (`grim.mjs`) locked to **244 golden test vectors** exported directly from DataCheck's Python `Decimal` backend (`grim_grimmer.py`).

Run locally with Node.js (≥ 20):

```sh
cd grim-reference
npm test
```

---

## Published Verification Excerpts (228 PNGs)

| Directory | P0 (`B0`) | P1 (`B1`) | Total PNGs | Index |
| --- | ---: | ---: | ---: | --- |
| [`2022naturecommunications`](./2022naturecommunications/) | 0 | 3 | **3** | [CSV](./2022naturecommunications/00_export_index.csv) |
| [`2026naturecommunications`](./2026naturecommunications/) | 58 | 40 | **98** | [CSV](./2026naturecommunications/00_export_index.csv) |
| [`2026nature`](./2026nature/) | 89 | 38 | **127** | [CSV](./2026nature/00_export_index.csv) |

Total: **228 PNGs**.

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
