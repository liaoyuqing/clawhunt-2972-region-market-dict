#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单元测试：地域与目标市场字典 AC1-AC3（工单 pid=2972）。

用法: python -m unittest discover -s tests -v
或  : python tests/test_validate.py
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_dict  # noqa: E402


class RegionMarketDictTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = validate_dict.load_json(validate_dict.JSON_PATH)
        cls.doc_text = validate_dict.DOC_PATH.read_text(encoding="utf-8")
        cls.results, cls.counts = validate_dict.validate(cls.doc, cls.doc_text)
        cls.ac2 = [r for r in cls.results if r[0] == "AC2"]
        cls.by_code = {r[0]: r for r in cls.results}

    def test_json_parseable(self):
        self.assertIsInstance(self.doc, dict)
        self.assertIn("items", self.doc)

    def test_ac1_counts(self):
        ok, desc, detail = self.by_code["AC1"][2], self.by_code["AC1"][1], self.by_code["AC1"][3]
        self.assertTrue(ok, desc + " " + detail)
        self.assertEqual(self.counts["domestic_cities"], 40)
        self.assertEqual(self.counts["overseas_regions"], 6)
        self.assertEqual(self.counts["summary_items"], 2)

    def test_ac2_fields_and_parents(self):
        for r in self.ac2:
            self.assertTrue(r[2], r[1] + " " + r[3])

    def test_ac3_address_granularity(self):
        self.assertTrue(self.by_code["AC3"][2], self.by_code["AC3"][1])

    def test_unique_codes(self):
        codes = [it["code"] for it in self.doc["items"]]
        self.assertEqual(len(codes), len(set(codes)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
