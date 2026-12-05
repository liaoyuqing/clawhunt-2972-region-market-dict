#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 region_market_dict.json 生成 region_market_dict.xlsx。

用法: python scripts/generate_xlsx.py
退出码: 0 成功，1 失败。
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "region_market_dict.json"
XLSX_PATH = ROOT / "region_market_dict.xlsx"
HEADERS = ["编码", "名称", "上级编码", "英文名", "排序值"]
KEYS = ["code", "name", "parent_code", "name_en", "sort_order"]


def main():
    try:
        doc = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        items = doc["items"]
        wb = Workbook()
        ws = wb.active
        ws.title = "地域与目标市场字典"

        header_font = Font(bold=True)
        header_fill = PatternFill("solid", fgColor="DDEBF7")
        ws.append(HEADERS)
        for cell in ws[1]:
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center")

        for it in items:
            ws.append([it[k] for k in KEYS])

        widths = [14, 26, 14, 34, 10]
        for i, w in enumerate(widths, start=1):
            ws.column_dimensions[get_column_letter(i)].width = w
        ws.freeze_panes = "A2"

        info = wb.create_sheet("说明")
        info.append(["字段", "说明"])
        for row in [
            ["编码", "地域/目标市场唯一编码，国内省/市两级、海外区域、汇总项各有编码规则"],
            ["名称", "中文名称"],
            ["上级编码", "所属上级的编码；根节点为空"],
            ["英文名", "英文名称"],
            ["排序值", "展示排序，整数，从小到大"],
            ["地址颗粒度", doc.get("address_granularity", "")],
        ]:
            info.append(row)
        for i, w in enumerate([16, 90], start=1):
            info.column_dimensions[get_column_letter(i)].width = w

        wb.save(XLSX_PATH)
        print("written:", XLSX_PATH)
        print("rows:", ws.max_row - 1)
        return 0
    except Exception as exc:
        print("ERROR:", exc)
        return 1


if __name__ == "__main__":
    sys.exit(main())
