#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建地域与目标市场字典（工单 pid=2972）的 JSON 交付物。

数据全部为虚构/公开通用数据：行政区划名称与常用业务城市均为通用名词，
不包含客户名称、真实企业或个人资料、真实门牌信息。
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "region_market_dict.json"

FIELDS = ["code", "name", "parent_code", "name_en", "sort_order"]

# (code, name, parent_code, name_en)
RAW_ITEMS = [
    ("ROOT", "地域与目标市场字典根节点", None, "Region and Target Market Dictionary Root"),
    ("CN", "中国", "ROOT", "China"),
    ("CN-01", "北京市", "CN", "Beijing"),
    ("CN-01-01", "北京市", "CN-01", "Beijing"),
    ("CN-02", "上海市", "CN", "Shanghai"),
    ("CN-02-01", "上海市", "CN-02", "Shanghai"),
    ("CN-03", "广东省", "CN", "Guangdong Province"),
    ("CN-03-01", "广州市", "CN-03", "Guangzhou"),
    ("CN-03-02", "深圳市", "CN-03", "Shenzhen"),
    ("CN-03-03", "珠海市", "CN-03", "Zhuhai"),
    ("CN-04", "江苏省", "CN", "Jiangsu Province"),
    ("CN-04-01", "南京市", "CN-04", "Nanjing"),
    ("CN-04-02", "苏州市", "CN-04", "Suzhou"),
    ("CN-04-03", "无锡市", "CN-04", "Wuxi"),
    ("CN-05", "浙江省", "CN", "Zhejiang Province"),
    ("CN-05-01", "杭州市", "CN-05", "Hangzhou"),
    ("CN-05-02", "宁波市", "CN-05", "Ningbo"),
    ("CN-06", "山东省", "CN", "Shandong Province"),
    ("CN-06-01", "济南市", "CN-06", "Jinan"),
    ("CN-06-02", "青岛市", "CN-06", "Qingdao"),
    ("CN-07", "四川省", "CN", "Sichuan Province"),
    ("CN-07-01", "成都市", "CN-07", "Chengdu"),
    ("CN-08", "湖北省", "CN", "Hubei Province"),
    ("CN-08-01", "武汉市", "CN-08", "Wuhan"),
    ("CN-09", "湖南省", "CN", "Hunan Province"),
    ("CN-09-01", "长沙市", "CN-09", "Changsha"),
    ("CN-10", "河南省", "CN", "Henan Province"),
    ("CN-10-01", "郑州市", "CN-10", "Zhengzhou"),
    ("CN-11", "陕西省", "CN", "Shaanxi Province"),
    ("CN-11-01", "西安市", "CN-11", "Xi'an"),
    ("CN-12", "福建省", "CN", "Fujian Province"),
    ("CN-12-01", "福州市", "CN-12", "Fuzhou"),
    ("CN-12-02", "厦门市", "CN-12", "Xiamen"),
    ("CN-13", "安徽省", "CN", "Anhui Province"),
    ("CN-13-01", "合肥市", "CN-13", "Hefei"),
    ("CN-14", "重庆市", "CN", "Chongqing"),
    ("CN-14-01", "重庆市", "CN-14", "Chongqing"),
    ("CN-15", "天津市", "CN", "Tianjin"),
    ("CN-15-01", "天津市", "CN-15", "Tianjin"),
    ("CN-16", "河北省", "CN", "Hebei Province"),
    ("CN-16-01", "石家庄市", "CN-16", "Shijiazhuang"),
    ("CN-17", "辽宁省", "CN", "Liaoning Province"),
    ("CN-17-01", "沈阳市", "CN-17", "Shenyang"),
    ("CN-17-02", "大连市", "CN-17", "Dalian"),
    ("CN-18", "云南省", "CN", "Yunnan Province"),
    ("CN-18-01", "昆明市", "CN-18", "Kunming"),
    ("CN-18-02", "大理市", "CN-18", "Dali"),
    ("CN-19", "黑龙江省", "CN", "Heilongjiang Province"),
    ("CN-19-01", "哈尔滨市", "CN-19", "Harbin"),
    ("CN-20", "吉林省", "CN", "Jilin Province"),
    ("CN-20-01", "长春市", "CN-20", "Changchun"),
    ("CN-21", "江西省", "CN", "Jiangxi Province"),
    ("CN-21-01", "南昌市", "CN-21", "Nanchang"),
    ("CN-22", "广西壮族自治区", "CN", "Guangxi Zhuang Autonomous Region"),
    ("CN-22-01", "南宁市", "CN-22", "Nanning"),
    ("CN-23", "贵州省", "CN", "Guizhou Province"),
    ("CN-23-01", "贵阳市", "CN-23", "Guiyang"),
    ("CN-24", "甘肃省", "CN", "Gansu Province"),
    ("CN-24-01", "兰州市", "CN-24", "Lanzhou"),
    ("CN-25", "新疆维吾尔自治区", "CN", "Xinjiang Uygur Autonomous Region"),
    ("CN-25-01", "乌鲁木齐市", "CN-25", "Urumqi"),
    ("CN-26", "内蒙古自治区", "CN", "Inner Mongolia Autonomous Region"),
    ("CN-26-01", "呼和浩特市", "CN-26", "Hohhot"),
    ("CN-27", "宁夏回族自治区", "CN", "Ningxia Hui Autonomous Region"),
    ("CN-27-01", "银川市", "CN-27", "Yinchuan"),
    ("CN-28", "青海省", "CN", "Qinghai Province"),
    ("CN-28-01", "西宁市", "CN-28", "Xining"),
    ("CN-29", "西藏自治区", "CN", "Tibet Autonomous Region"),
    ("CN-29-01", "拉萨市", "CN-29", "Lhasa"),
    ("CN-30", "海南省", "CN", "Hainan Province"),
    ("CN-30-01", "海口市", "CN-30", "Haikou"),
    ("CN-31", "山西省", "CN", "Shanxi Province"),
    ("CN-31-01", "太原市", "CN-31", "Taiyuan"),
    ("OS", "海外", "ROOT", "Overseas"),
    ("OS-01", "东南亚", "OS", "Southeast Asia"),
    ("OS-02", "中东", "OS", "Middle East"),
    ("OS-03", "欧洲", "OS", "Europe"),
    ("OS-04", "北美", "OS", "North America"),
    ("OS-05", "日韩", "OS", "Japan and South Korea"),
    ("OS-06", "其他", "OS", "Other Regions"),
    ("SUM-CN", "全国", "ROOT", "Nationwide"),
    ("SUM-GL", "全球", "ROOT", "Global"),
]

ADDRESS_GRANULARITY = "企业注册地址只记录到区县（区、县、县级市）层级，不记录街道、门牌号等更细颗粒。"


def build():
    items = []
    for idx, (code, name, parent, name_en) in enumerate(RAW_ITEMS, start=1):
        items.append({
            "code": code,
            "name": name,
            "parent_code": parent,
            "name_en": name_en,
            "sort_order": idx,
        })
    doc = {
        "dict_code": "S1-DD-023",
        "dict_name": "地域与目标市场字典",
        "dict_name_en": "Region and Target Market Dictionary",
        "order_pid": 2972,
        "version": "1.0.0",
        "generated_at": datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%dT%H:%M:%S+08:00"),
        "fields": FIELDS,
        "address_granularity": ADDRESS_GRANULARITY,
        "items": items,
    }
    out = json.dumps(doc, ensure_ascii=False, indent=2) + "\n"
    OUT_PATH.write_text(out, encoding="utf-8")
    return doc


if __name__ == "__main__":
    doc = build()
    print("written:", OUT_PATH)
    print("items:", len(doc["items"]))
