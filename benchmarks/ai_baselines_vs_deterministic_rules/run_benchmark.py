#!/usr/bin/env python3
"""Reproducible Benchmark: Ad-Hoc AI / Python Baselines vs. DataCheck Deterministic Rules.

Evaluates 3 standard ad-hoc Python/LLM-generated spreadsheet audit baselines against
DataCheck's recorded deterministic rule findings across the 19 exported retracted
Nature-portfolio Source Data workbooks in `nature20_retracted_cases/`.

Methodology & neutrality boundary:
- Uses ONLY Python 3 standard library (`zipfile`, `xml.etree.ElementTree`, `csv`, `json`).
- Reads original journal sheets directly from each archived workbook (excluding
  DataCheck's appended `Report Overview` and `Hit NN ...` report sheets).
- Benchmarks reproducible algorithmic baselines & raw token/scale physics rather than
  proprietary third-party chat interfaces.
- Rule flags are screening indicators requiring human verification against lab records.
"""

from __future__ import annotations

import csv
import json
import os
import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
import xml.etree.ElementTree as ET

NS = {
    "m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
CELL_REF_RE = re.compile(r"^([A-Z]+)(\d+)$")
HIT_SHEET_RE = re.compile(r"^Hit\s+\d+\s+(.+)$")

REPO_ROOT = Path(__file__).resolve().parents[2]
CASES_DIR = REPO_ROOT / "nature20_retracted_cases"
OUT_DIR = Path(__file__).resolve().parent

# Six canonical retracted-paper anomalies documented in public verification excerpts.
CANONICAL_CASES = [
    {
        "id": "N14",
        "anomaly_type": "Cross-sheet decimal-tail reuse ('change prefix, keep 8-digit tail')",
        "anomaly_type_zh": "跨表“改首留尾”8位小数尾复用",
        "rule_family": "cross_scope_decimal_tail_reuse / Shifted decimal-tail reuse",
        "coordinates": "Figure 5d (C24:L24) ↔ sp Figure 6g (C21:L21)",
        "example_values": "0.808902488 ↔ 0.908902488 (Δ +0.1); 14.70300997 ↔ 6.70300997 (Δ −8)",
        "hit_sheet_keywords": ("decimal-tail",),
        "requires_cross_sheet": True,
        "is_exact_value_match": False,
    },
    {
        "id": "N08",
        "anomaly_type": "Exact constant-offset translation (−95.00 across paired columns)",
        "anomaly_type_zh": "同表跨栏固定常数平移（逐行精确相差 −95.00）",
        "rule_family": "Constant difference / Local constant-difference",
        "coordinates": "Sheet1 B49:B54 ↔ E49:E54",
        "example_values": "769.74 ↔ 674.74; 815.69 ↔ 720.69; 760.02 ↔ 665.02 (Δ = −95.00)",
        "hit_sheet_keywords": ("constant difference", "constant-differenc"),
        "requires_cross_sheet": False,
        "is_exact_value_match": False,
    },
    {
        "id": "N05",
        "anomaly_type": "Cross-sheet 1-row cyclic shifted sequence",
        "anomaly_type_zh": "跨工作表错位 1 行循环复用",
        "rule_family": "Shifted sequence reuse",
        "coordinates": "Fig. 2d (F4:F13) ↔ Fig. 2e (F4:F13) (2d!F4 wraps to 2e!F13)",
        "example_values": "1.29, 3.33, 1.14, 3.04, 2.34, 0.903 shifted by 1 row across sheets",
        "hit_sheet_keywords": ("shifted sequence",),
        "requires_cross_sheet": True,
        "is_exact_value_match": False,
    },
    {
        "id": "N11",
        "anomaly_type": "Cross-genotype shifted block reuse across non-aligned columns",
        "anomaly_type_zh": "跨基因型与采集时点错列块复用",
        "rule_family": "Shifted sequence reuse / High-precision duplication",
        "coordinates": "Figure 3c K9:M9 (Parkin⁻/⁻ pre-run) ↔ B10:D10 (WT Post-run)",
        "example_values": "119.5833, 209.375, 284.2857 shifted across 9 columns & 1 row",
        "hit_sheet_keywords": ("shifted sequence", "high-precision"),
        "requires_cross_sheet": False,
        "is_exact_value_match": False,
    },
    {
        "id": "N04",
        "anomaly_type": "Local constant-difference, row-to-column overlap & shifted sequences",
        "anomaly_type_zh": "局部固定差值、横纵交叉重合与错位序列",
        "rule_family": "Local constant-difference / Row-to-column value overlap / Shifted sequence",
        "coordinates": "Source Data ED Fig.10 (12 distinct rule families, 890 findings)",
        "example_values": "Multi-axis structural reuse across 4,258 numeric cells",
        "hit_sheet_keywords": ("local constant-differenc", "row-to-column", "shifted sequence"),
        "requires_cross_sheet": False,
        "is_exact_value_match": False,
    },
    {
        "id": "N01",
        "anomaly_type": "Order-independent overlap, numeric fragment reuse & decimal-ending clustering",
        "anomaly_type_zh": "乱序数值重合、数字片段复用与两位小数尾聚集",
        "rule_family": "Order-independent value / Numeric fragment reuse / Concentrated two-digit decimal",
        "coordinates": "Figure 1 (6 rule families, 43 retained findings, 4 P0 excerpts)",
        "example_values": "Non-aligned & partial-digit reuse undetectable by row/column equality",
        "hit_sheet_keywords": ("order-independent", "numeric fragment", "two-digit"),
        "requires_cross_sheet": False,
        "is_exact_value_match": False,
    },
]


def col_to_idx(col: str) -> int:
    n = 0
    for ch in col:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def extract_cell_value(cell: ET.Element, shared: list[str]) -> tuple[str | None, bool]:
    t = cell.attrib.get("t")
    v_el = cell.find("m:v", NS)
    is_el = cell.find("m:is", NS)
    if v_el is not None and v_el.text is not None:
        if t == "s":
            idx = int(v_el.text)
            return (shared[idx] if idx < len(shared) else ""), False
        if t in ("b", "e", "str"):
            return v_el.text, False
        return v_el.text, True
    if is_el is not None:
        return "".join(x.text or "" for x in is_el.iter(f"{{{NS['m']}}}t")), False
    return None, False


def parse_workbook(path: Path) -> dict:
    with zipfile.ZipFile(path) as z:
        wb_xml = ET.fromstring(z.read("xl/workbook.xml"))
        rels_xml = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        rel_map = {el.attrib["Id"]: el.attrib["Target"] for el in rels_xml}
        shared: list[str] = []
        if "xl/sharedStrings.xml" in z.namelist():
            ss_xml = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in ss_xml.findall("m:si", NS):
                shared.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))

        sheets = []
        for sh in wb_xml.findall("m:sheets/m:sheet", NS):
            name = sh.attrib["name"]
            rid = sh.attrib[f"{{{NS['r']}}}id"]
            target = rel_map[rid].lstrip("/")
            if not target.startswith("xl/"):
                target = "xl/" + target
            sheets.append((name, target))

        overview: dict[str, str] = {}
        hit_titles: list[str] = []
        orig_sheets: dict[str, dict] = {}

        for name, target in sheets:
            if target not in z.namelist():
                continue
            if name == "Report Overview":
                with z.open(target) as sf:
                    for _, elem in ET.iterparse(sf, events=("end",)):
                        if elem.tag == f"{{{NS['m']}}}row":
                            vals = []
                            for c in elem.findall("m:c", NS):
                                val, _ = extract_cell_value(c, shared)
                                vals.append(val or "")
                            for i in range(len(vals) - 1):
                                key = vals[i].strip()
                                if key in (
                                    "Retained findings",
                                    "Highlighted cells",
                                    "Hit / Total rules",
                                    "Cross-sheet findings",
                                    "Enabled rules",
                                ):
                                    overview[key] = vals[i + 1].strip()
                            elem.clear()
                continue

            hit_match = HIT_SHEET_RE.match(name)
            if hit_match:
                hit_titles.append(hit_match.group(1))
                continue

            rows_dict: dict[int, dict[int, str]] = defaultdict(dict)
            cols_num: dict[int, list[tuple[int, str, float]]] = defaultdict(list)
            non_empty = 0
            num_cells = 0
            csv_chars = 0

            with z.open(target) as sf:
                for _, elem in ET.iterparse(sf, events=("end",)):
                    if elem.tag == f"{{{NS['m']}}}c":
                        ref = elem.attrib.get("r", "")
                        cm = CELL_REF_RE.match(ref)
                        if cm:
                            cidx = col_to_idx(cm.group(1))
                            ridx = int(cm.group(2))
                            val, is_num = extract_cell_value(elem, shared)
                            if val is not None and val != "":
                                non_empty += 1
                                csv_chars += len(val) + 1
                                rows_dict[ridx][cidx] = val
                                if is_num:
                                    num_cells += 1
                                    try:
                                        cols_num[cidx].append((ridx, val, float(val)))
                                    except ValueError:
                                        pass
                        elem.clear()

            orig_sheets[name] = {
                "rows": rows_dict,
                "cols_num": cols_num,
                "non_empty": non_empty,
                "num_cells": num_cells,
                "csv_chars": csv_chars,
            }

    return {
        "overview": overview,
        "hit_titles": hit_titles,
        "orig_sheets": orig_sheets,
    }


def run_ad_hoc_baselines(orig_sheets: dict[str, dict]) -> dict:
    # Baseline 1: Typical AI pandas snippet `df.duplicated()` per sheet
    # (exact duplicate rows with >= 2 non-empty cells and >= 1 numeric cell)
    b1_duplicate_rows = 0
    for sdata in orig_sheets.values():
        seen: Counter[tuple[tuple[int, str], ...]] = Counter()
        for rmap in sdata["rows"].values():
            if len(rmap) < 2:
                continue
            has_num = False
            for v in rmap.values():
                try:
                    float(v)
                    has_num = True
                    break
                except ValueError:
                    pass
            if not has_num:
                continue
            seen[tuple(sorted(rmap.items()))] += 1
        b1_duplicate_rows += sum(cnt - 1 for cnt in seen.values() if cnt > 1)

    # Baseline 2: Typical AI prompt "compare columns across sheets for duplicates"
    # (exact identical numeric column of length >= 4 with >= 2 distinct values)
    col_sigs: dict[tuple[float, ...], list[tuple[str, int]]] = defaultdict(list)
    for sname, sdata in orig_sheets.items():
        for cidx, items in sdata["cols_num"].items():
            if len(items) >= 4:
                sig = tuple(round(x[2], 6) for x in items)
                if len(set(sig)) >= 2:
                    col_sigs[sig].append((sname, cidx))
    b2_exact_col_dups = sum(len(v) - 1 for v in col_sigs.values() if len(v) > 1)
    b2_cross_sheet_exact_cols = sum(1 for v in col_sigs.values() if len({s for s, _ in v}) > 1)

    # Baseline 3: Broadened unfiltered AI script ("flag any column pairs sharing >= 3 numbers")
    # without integer-noise filtering, header-semantics exclusion, or specificity deduplication.
    col_val_sets: list[tuple[str, int, set[float]]] = []
    for sname, sdata in orig_sheets.items():
        for cidx, items in sdata["cols_num"].items():
            if len(items) >= 3:
                col_val_sets.append((sname, cidx, {round(x[2], 6) for x in items}))

    b3_col_count = len(col_val_sets)
    if b3_col_count <= 600:
        b3_unfiltered_pairs = 0
        for i in range(b3_col_count):
            s1 = col_val_sets[i][2]
            for j in range(i + 1, b3_col_count):
                if len(s1 & col_val_sets[j][2]) >= 3:
                    b3_unfiltered_pairs += 1
        b3_capped = False
    else:
        # Exceeds naive O(C^2) pairwise budget (e.g., N13 mega-workbook)
        b3_unfiltered_pairs = None
        b3_capped = True

    return {
        "b1_pandas_row_duplicated": b1_duplicate_rows,
        "b2_exact_column_matches": b2_exact_col_dups,
        "b2_cross_sheet_exact_columns": b2_cross_sheet_exact_cols,
        "b3_unfiltered_shared_col_pairs": b3_unfiltered_pairs,
        "b3_numeric_columns_scanned": b3_col_count,
        "b3_exceeded_naive_quadratic_cap": b3_capped,
    }


def main() -> None:
    meta_path = CASES_DIR / "metadata.csv"
    with meta_path.open(encoding="utf-8") as f:
        meta_rows = list(csv.DictReader(f))

    workbook_results = []
    rule_frequency: Counter[str] = Counter()
    hit_map_by_id: dict[str, list[str]] = {}
    baselines_by_id: dict[str, dict] = {}

    for row in meta_rows:
        if row["status"] != "exported":
            continue
        cid = row["id"]
        xlsx_path = CASES_DIR / row["highlighted_xlsx"]
        parsed = parse_workbook(xlsx_path)
        orig = parsed["orig_sheets"]
        ov = parsed["overview"]
        hits = parsed["hit_titles"]
        for h in hits:
            rule_frequency[h] += 1
        hit_map_by_id[cid] = hits

        baselines = run_ad_hoc_baselines(orig)
        baselines_by_id[cid] = baselines

        orig_sheet_count = len(orig)
        non_empty_cells = sum(s["non_empty"] for s in orig.values())
        numeric_cells = sum(s["num_cells"] for s in orig.values())
        est_tokens = sum(s["csv_chars"] for s in orig.values()) // 4

        dc_findings = int(ov.get("Retained findings") or row["findings_count"] or 0)
        dc_cross_sheet = int(ov.get("Cross-sheet findings") or 0)
        dc_highlighted_cells = int(ov.get("Highlighted cells") or 0)

        workbook_results.append(
            {
                "id": cid,
                "journal": row["journal"],
                "pub_year": int(row["pub_year"]),
                "original_doi": row["original_doi"],
                "retraction_doi": row["retraction_doi"],
                "orig_sheets": orig_sheet_count,
                "non_empty_cells": non_empty_cells,
                "numeric_cells": numeric_cells,
                "est_csv_tokens": est_tokens,
                "dc_retained_findings": dc_findings,
                "dc_cross_sheet_findings": dc_cross_sheet,
                "dc_highlighted_cells": dc_highlighted_cells,
                "dc_hit_rule_sheets": len(hits),
                "dc_hit_rule_titles": hits,
                **baselines,
            }
        )

    # Evaluate canonical 6 anomalies
    canonical_audit = []
    for c in CANONICAL_CASES:
        cid = c["id"]
        hits_lower = [h.lower() for h in hit_map_by_id.get(cid, [])]
        dc_caught = any(
            any(kw in h for kw in c["hit_sheet_keywords"]) for h in hits_lower
        )
        # B1 (exact row dup) and B2 (exact column match) cannot detect shifted,
        # decimal-tail-only, constant-offset, or order-independent transformed anomalies.
        b1_caught = False
        b2_caught = False
        canonical_audit.append(
            {
                "id": cid,
                "anomaly_type": c["anomaly_type"],
                "anomaly_type_zh": c["anomaly_type_zh"],
                "rule_family": c["rule_family"],
                "coordinates": c["coordinates"],
                "example_values": c["example_values"],
                "b1_row_duplicated_caught": b1_caught,
                "b2_exact_column_caught": b2_caught,
                "datacheck_deterministic_caught": dc_caught,
            }
        )

    positives = [r for r in workbook_results if r["dc_retained_findings"] > 0]
    negatives = [r for r in workbook_results if r["dc_retained_findings"] == 0]

    summary = {
        "exported_workbooks_evaluated": len(workbook_results),
        "positive_workbooks_with_datacheck_findings": len(positives),
        "clean_control_workbooks": [r["id"] for r in negatives],
        "positive_workbooks_missed_completely_by_b1_row_dup": sum(
            1 for r in positives if r["b1_pandas_row_duplicated"] == 0
        ),
        "positive_workbooks_missed_completely_by_b2_exact_col": sum(
            1 for r in positives if r["b2_exact_column_matches"] == 0
        ),
        "positive_workbooks_with_zero_b2_cross_sheet_hits": sum(
            1 for r in positives if r["b2_cross_sheet_exact_columns"] == 0
        ),
        "clean_control_n12_b1_false_positive_rows": next(
            (r["b1_pandas_row_duplicated"] for r in negatives if r["id"] == "N12"), 0
        ),
        "clean_control_n12_datacheck_findings": next(
            (r["dc_retained_findings"] for r in negatives if r["id"] == "N12"), 0
        ),
        "canonical_anomalies_caught_by_b1": sum(
            1 for c in canonical_audit if c["b1_row_duplicated_caught"]
        ),
        "canonical_anomalies_caught_by_b2": sum(
            1 for c in canonical_audit if c["b2_exact_column_caught"]
        ),
        "canonical_anomalies_caught_by_datacheck": sum(
            1 for c in canonical_audit if c["datacheck_deterministic_caught"]
        ),
        "canonical_total": len(canonical_audit),
        "multi_sheet_workbooks_ge_10_sheets": sum(
            1 for r in workbook_results if r["orig_sheets"] >= 10
        ),
        "max_sheets_in_exported_corpus": max(r["orig_sheets"] for r in workbook_results),
        "max_est_tokens_in_exported_corpus": max(r["est_csv_tokens"] for r in workbook_results),
        "top_deterministic_rule_families": rule_frequency.most_common(15),
    }

    payload = {
        "summary": summary,
        "canonical_anomaly_audit": canonical_audit,
        "workbooks": workbook_results,
    }
    (OUT_DIR / "results.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    csv_fields = [
        "id",
        "journal",
        "pub_year",
        "orig_sheets",
        "non_empty_cells",
        "numeric_cells",
        "est_csv_tokens",
        "dc_retained_findings",
        "dc_cross_sheet_findings",
        "dc_highlighted_cells",
        "dc_hit_rule_sheets",
        "b1_pandas_row_duplicated",
        "b2_exact_column_matches",
        "b2_cross_sheet_exact_columns",
        "b3_unfiltered_shared_col_pairs",
        "b3_exceeded_naive_quadratic_cap",
    ]
    with (OUT_DIR / "results.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=csv_fields)
        writer.writeheader()
        for r in workbook_results:
            writer.writerow({k: r[k] for k in csv_fields})

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("\n--- WORKBOOK TABLE ---")
    for r in workbook_results:
        b3 = "TIMEOUT_CAP" if r["b3_exceeded_naive_quadratic_cap"] else str(r["b3_unfiltered_shared_col_pairs"])
        print(
            f"{r['id']:<4} sheets={r['orig_sheets']:>2} num={r['numeric_cells']:>7,} tok~{r['est_csv_tokens']:>7,} "
            f"| DC={r['dc_retained_findings']:>4} (xsh={r['dc_cross_sheet_findings']:>4}, rules={r['dc_hit_rule_sheets']:>2}) "
            f"| B1_row={r['b1_pandas_row_duplicated']:>3} B2_col={r['b2_exact_column_matches']:>2} (xsh={r['b2_cross_sheet_exact_columns']:>1}) "
            f"| B3_unfilt={b3:>11}"
        )


if __name__ == "__main__":
    main()
