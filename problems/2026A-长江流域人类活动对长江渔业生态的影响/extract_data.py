import pandas as pd
from pathlib import Path

output_dir = Path(__file__).parent

# 1. 长江江豚野外种群数量变化
df_porpoise = pd.DataFrame({
    "年份": ["2006年", "2012年", "2017年", "2022年"],
    "种群数量（头）": [1800, 1045, 1012, 1249],
    "备注": ["首次全流域普查", "—", "—", "首次止跌回升（较2017年+23.4%）"]
})

# 2. 长江干流分段鱼类资源详情（2022年）
df_mainstream = pd.DataFrame({
    "河段": ["长江上游（宜宾至重庆）", "三峡库区（重庆至宜昌）", "长江中游（宜昌至湖口）", "长江下游（湖口至常熟）", "长江口（常熟以下）"],
    "土著鱼类种类数": [96, 85, 77, 91, 40],
    "香农-威纳多样性指数": [3.1, 3.0, 3.1, 2.9, 2.1],
    "单位捕捞量(kg)": [1.6, 2.0, 2.2, 1.2, None],
    "同比2021年": ["+33.3%", "-9.1%", "+69.2%", "持平", "+198.2%(资源密度)"]
})

# 3. 重要支流鱼类资源（2022年）
df_tributaries = pd.DataFrame({
    "支流": ["大渡河", "岷江", "沱江", "赤水河", "嘉陵江", "乌江", "汉江"],
    "土著鱼类种类数": [38, 65, 71, 87, 64, 43, 69],
    "香农-威纳指数": [2.4, 3.2, 3.4, 3.1, 3.1, 2.6, 3.2],
    "单位捕捞量(kg)": [0.3, 2.2, 1.3, 1.04, 0.7, 2.0, 2.1]
})

# 4. 各水域完整性指数评分（2022年）
df_integrity = pd.DataFrame({
    "水域": ["长江干流", "洞庭湖", "鄱阳湖", "赤水河", "大渡河", "岷江", "沱江", "嘉陵江", "乌江", "汉江"],
    "完整性指数": [47.8, 55.0, 52.2, 80.0, 27.8, 36.7, 42.2, 40.0, 46.7, 44.4],
    "评价等级": ["较差", "较差", "较差", "良", "差", "差", "较差", "较差", "较差", "较差"],
    "同比2021年": [7.1, 13.3, 5.5, 0, None, None, None, None, None, None]
})

# 5. 四大家鱼卵苗资源量（监利断面）
df_four_fish = pd.DataFrame({
    "年份": ["2020年", "2021年", "2022年"],
    "卵苗资源量（亿粒·尾）": [50.0, 59.0, 78.7],
    "同比变化": [None, None, "+33.6%"]
})

# 6. 水质年际变化（I~III类水质断面占比）
df_water_quality = pd.DataFrame({
    "年份": ["2018年", "2019年", "2020年", "2021年", "2022年"],
    "I~III类水质断面占比(%)": [88, 93, 98, 97, 98.1]
})

# 7. 外来物种总体情况（各水域）
df_invasive = pd.DataFrame({
    "水域": ["长江上游", "三峡库区", "长江中游", "长江下游", "长江口", "洞庭湖", "鄱阳湖", "大渡河", "岷江", "沱江", "赤水河", "嘉陵江", "乌江", "汉江"],
    "外来鱼种类数": [10, 11, 5, 1, 1, 3, 3, 5, 7, 2, 5, 2, 1, 4],
    "数量（尾）": [81, 146, 148, 1, 3, 6, 5, 14, 271, 11, 12, 14, 396, 25]
})

# 8. 重点保护物种（2022年）
df_protected = pd.DataFrame({
    "物种": ["岩原鲤", "重口裂腹鱼", "胭脂鱼", "青石爬鮡", "长薄鳅", "圆口铜鱼", "多鳞白甲鱼", "鲈鲤"],
    "监测数量（尾）": [893, 311, 259, 151, 50, 34, 31, 16]
})

# 9. 水文数据 - 大通站年际变化
df_hydrology = pd.DataFrame({
    "年份": ["2018年", "2019年", "2020年", "2021年", "2022年"],
    "年径流量（亿m³）": [9200, 10000, 10500, 9640, 7712]
})

# 保存到Excel，每个表格一个sheet
with pd.ExcelWriter(output_dir / "附件3_关键数据.xlsx", engine="openpyxl") as writer:
    df_porpoise.to_excel(writer, sheet_name="长江江豚种群", index=False)
    df_mainstream.to_excel(writer, sheet_name="长江干流分段", index=False)
    df_tributaries.to_excel(writer, sheet_name="重要支流", index=False)
    df_integrity.to_excel(writer, sheet_name="完整性指数", index=False)
    df_four_fish.to_excel(writer, sheet_name="四大家鱼卵苗", index=False)
    df_water_quality.to_excel(writer, sheet_name="水质年际变化", index=False)
    df_invasive.to_excel(writer, sheet_name="外来物种", index=False)
    df_protected.to_excel(writer, sheet_name="重点保护物种", index=False)
    df_hydrology.to_excel(writer, sheet_name="水文大通站", index=False)

print(f"数据已保存到: {output_dir / '附件3_关键数据.xlsx'}")
