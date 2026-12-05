#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验地域与目标市场字典是否满足 AC1-AC3，并核对 xlsx。

用法: python scripts/validate_dict.py
退出码: 0 全部通过，1 存在不通过项，2 运行错误。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "region_market_dict.json"
DOC_PATH = ROOT / "docs" / "address_granularity.md"
XLSX_PATH = ROOT / "region_market_dict.xlsx"
FIELDS = ["code", "name", "parent_code", "name_en", "sort_order"]

EXPECTED_DOMESTIC_CITIES = 40
EXPECTED_OVERSEAS_REGIONS = 6
EXPECTED_SUMMARY_ITEMS = 2


def is_domestic_city(item):
    parts = str(item.get("code", "")).split("-")
    return len(parts) == 3 and parts[0] == "CN" and parts[1].isdigit() and parts[2].isdigit()


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(doc, doc_text):
    results = []
    items = doc.get("items", [])
    codes = {it.get("code") for it in items}

    # --- AC2: 字段齐全 ---
    missing_fields = []
    for i, it in enumerate(items):
        for f in FIELDS:
            if f not in it:
                missing_fields.append(f"items[{i}](code={it.get('code')}) 缺少 {f}")
    results.append(("AC2", "每项含编码/名称/上级编码/英文名/排序值", not missing_fields, "; ".join(missing_fields)))

    # --- AC2: 上级编码都存在 ---
    bad_parents = []
    for it in items:
        pc = it.get("parent_code")
        if pc is not None and pc not in codes:
            bad_parents.append(f"{it.get('code')} -> {pc}")
    results.append(("AC2", "上级编码全部存在", not bad_parents, "; ".join(bad_parents)))

    # --- AC1: 数量 ---
    cities = [it for it in items if is_domestic_city(it)]
    regions = [it for it in items if str(it.get("code", "")).startswith("OS-")]
    summaries = [it for it in items if str(it.get("code", "")).startswith("SUM-")]
    counts = {
        "domestic_cities": len(cities),
        "overseas_regions": len(regions),
        "summary_items": len(summaries),
    }
    ac1_ok = (
        len(cities) == EXPECTED_DOMESTIC_CITIES
        and len(regions) == EXPECTED_OVERSEAS_REGIONS
        and len(summaries) == EXPECTED_SUMMARY_ITEMS
    )
    results.append(("AC1",
                    f"国内城市 {len(cities)}（期望 {EXPECTED_DOMESTIC_CITIES}）；海外区域 {len(regions)}（期望 {EXPECTED_OVERSEAS_REGIONS}）；汇总项 {len(summaries)}（期望 {EXPECTED_SUMMARY_ITEMS}）",
                    ac1_ok, ""))

    # --- AC3: 地址颗粒度写明 ---
    granularity = doc.get("address_granularity", "")
    ac3_ok = (
        ("只记录到区县" in granularity)
        and ("门牌" in granularity)
        and bool(doc_text)
        and ("只记录到区县" in doc_text)
        and ("门牌" in doc_text)
    )
    results.append(("AC3", "字典元数据与地址颗粒度说明均写明地址只记录到区县、不记录门牌", ac3_ok, ""))

    # --- XLSX 辅助检查 ---
    try:
        from openpyxl import load_workbook
        wb = load_workbook(XLSX_PATH)
        ws = wb.active
        xlsx_rows = ws.max_row - 1
        xlsx_ok = xlsx_rows == len(items)
        results.append(("XLSX", f"openpyxl 打开成功，数据行 {xlsx_rows}，与 JSON 条目数 {len(items)} 一致", xlsx_ok, ""))
    except Exception as exc:
        results.append(("XLSX", f"openpyxl 检查失败: {exc}", False, ""))

    return results, counts


def main():
    try:
        doc = load_json(JSON_PATH)
    except Exception as exc:
        print("FAIL 读取 JSON 失败:", exc)
        return 2
    doc_text = DOC_PATH.read_text(encoding="utf-8") if DOC_PATH.exists() else ""
    results, counts = validate(doc, doc_text)
    print("== 地域与目标市场字典校验 ==")
    print("JSON 文件:", JSON_PATH)
    print("条目总数:", len(doc.get("items", [])))
    for code, desc, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {code}: {desc}")
        if detail:
            print("        详情:", detail)
    all_ok = all(ok for _, _, ok, _ in results)
    print("counts:", json.dumps(counts, ensure_ascii=False))
    print("RESULT:", "ALL PASS" if all_ok else "HAS FAIL")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
