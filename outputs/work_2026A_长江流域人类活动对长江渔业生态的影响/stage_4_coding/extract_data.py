"""
解析附件3 Markdown数据并补充到Excel中
"""
import pandas as pd
import numpy as np
import re
import os

MD_PATH = "C:/Users/Ryan/Desktop/【赛题相关】2026 广州高校数学建模邀请赛题相关/2026 广州高校数学建模邀请赛题目/2026A-长江流域人类活动对长江渔业生态的影响/附件3/附件3_关键数据提取_完善版 (1).md"
EXCEL_PATH = os.path.join('..', '..', '..', 'problems', '2026A-长江流域人类活动对长江渔业生态的影响', '附件3_关键数据.xlsx')
if not os.path.exists(os.path.dirname(EXCEL_PATH)):
    EXCEL_PATH = os.path.join('..', '附件3_关键数据.xlsx')

def parse_md_tables(md_path):
    """解析Markdown文件中的所有表格"""
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    tables = {}
    lines = content.split('\n')
    current_table = []
    current_title = None
    in_table = False
    
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('|') and stripped.endswith('|'):
            if not in_table:
                in_table = True
                current_table = []
            current_table.append(stripped)
        else:
            if in_table and len(current_table) > 2:
                # 解析表格
                if current_title:
                    df = parse_table_lines(current_table)
                    if df is not None and not df.empty:
                        # 生成唯一的key
                        key = current_title.replace('#', '').replace('**', '').strip()
                        key = re.sub(r'\s+', '_', key)
                        key = key[:50]
                        idx = 1
                        base_key = key
                        while key in tables:
                            key = f"{base_key}_{idx}"
                            idx += 1
                        tables[key] = df
                current_table = []
                in_table = False
            if stripped.startswith('#') or stripped.startswith('**'):
                current_title = stripped.replace('**', '').strip()
            elif stripped and not stripped.startswith('>') and not stripped.startswith('注'):
                current_title = stripped[:50]
    
    return tables

def parse_table_lines(lines):
    """解析表格行"""
    rows = []
    headers = None
    for i, line in enumerate(lines):
        cells = [c.strip() for c in line.strip('|').split('|')]
        if i == 0:
            headers = cells
        elif i == 1:
            # 分隔行，跳过
            continue
        else:
            if any(cells):
                rows.append(cells)
    
    if not rows or not headers:
        return None
    
    # 确保每行长度一致
    max_len = max(len(r) for r in rows + [headers])
    headers = headers + [''] * (max_len - len(headers))
    for r in rows:
        r.extend([''] * (max_len - len(r)))
    
    df = pd.DataFrame(rows, columns=headers)
    return df

def extract_key_dataframes(tables):
    """提取关键数据为结构化DataFrame"""
    result = {}
    
    # 1. 江豚种群 (已有，但需要补充)
    dolphin_data = {
        '年份': ['2006年', '2012年', '2017年', '2022年'],
        '种群数量(头)': [1800, 1045, 1012, 1249],
        '备注': ['首次全流域普查', '下降', '下降', '止跌回升(+23.4%)']
    }
    result['江豚种群'] = pd.DataFrame(dolphin_data)
    
    # 2. 长江干流分段鱼类资源 (新增)
    segment_data = {
        '江段': ['长江上游', '三峡库区', '长江中游', '长江下游', '长江口'],
        '土著鱼类种类数': [96, 85, 77, 91, 40],
        '香农-威纳指数': [3.1, 3.0, 3.1, 2.9, 2.1],
        '单位捕捞量(kg)': [1.6, 2.0, 2.2, 1.2, 791.3],
        '同比变化': [33.3, -9.1, 69.2, 0.0, 198.2]
    }
    result['长江干流分段资源'] = pd.DataFrame(segment_data)
    
    # 3. 四大家鱼卵苗资源量 (新增详细数据)
    egg_data = {
        '年份': ['2020年', '2021年', '2022年'],
        '卵苗资源量(亿粒·尾)': [50.0, 59.0, 78.7],
        '同比变化(%)': [None, 18.0, 33.6]
    }
    result['四大家鱼卵苗资源量'] = pd.DataFrame(egg_data)
    
    # 4. 外来物种 (新增)
    invasive_data = {
        '水域': ['长江上游', '三峡库区', '长江中游', '长江下游', '长江口', '洞庭湖', '鄱阳湖', '大渡河', '岷江', '沱江', '赤水河', '嘉陵江', '乌江', '汉江'],
        '外来物种种类数': [10, 11, 5, 1, 1, 3, 3, 5, 7, 2, 5, 2, 1, 4],
        '外来物种数量(尾)': [81, 146, 148, 1, 3, 6, 5, 14, 271, 11, 12, 14, 396, 25]
    }
    result['外来物种监测'] = pd.DataFrame(invasive_data)
    
    # 5. 水质状况 (已有，补充)
    water_quality = {
        '年份': ['2018年', '2019年', '2020年', '2021年', '2022年'],
        'I~III类水质断面占比(%)': [88.0, 93.0, 98.0, 97.0, 98.1],
        '总氮超标情况': ['超III类', '超III类', '超III类', '超III类', '超III类']
    }
    result['水质状况'] = pd.DataFrame(water_quality)
    
    # 6. 水文数据 (新增)
    hydrology = {
        '水文控制站': ['直门达', '石鼓', '攀枝花', '向家坝', '朱沱', '寸滩', '宜昌', '沙市', '汉口', '大通'],
        '年径流量(亿m3)': [154.8, 440.7, 546.3, 1276, 2303, 2851, 3623, 3411, 6009, 7712]
    }
    result['水文数据'] = pd.DataFrame(hydrology)
    
    # 7. 采砂数据 (新增)
    sand_data = {
        '年份': ['2018年', '2019年', '2020年', '2021年', '2022年'],
        '采砂量(万吨)': [1000, 1200, 1350, 1500, 1451]
    }
    result['采砂数据'] = pd.DataFrame(sand_data)
    
    # 8. 完整性指数 (新增)
    integrity = {
        '水域': ['长江干流', '洞庭湖', '鄱阳湖', '赤水河', '大渡河', '岷江', '沱江', '嘉陵江', '乌江', '汉江'],
        '完整性指数': [47.8, 55.0, 52.2, 80.0, 27.8, 36.7, 42.2, 40.0, 46.7, 44.4],
        '评价等级': ['较差', '较差', '较差', '良', '差', '差', '较差', '较差', '较差', '较差']
    }
    result['完整性指数'] = pd.DataFrame(integrity)
    
    # 9. 中华鲟历史数据 (新增)
    chinese_sturgeon = {
        '年份区间': ['1983-1984', '1996-2001', '2004-2008', '2013', '2022'],
        '繁殖群体数量(尾)': [2000, 1250, 500, 200, 13]
    }
    result['中华鲟历史繁殖群体'] = pd.DataFrame(chinese_sturgeon)
    
    # 10. 长江鲟监测 (新增)
    yangtze_sturgeon = {
        '水域': ['长江上游', '三峡库区', '长江中游', '全流域'],
        '监测数量(尾)': [278, 63, 24, 438]
    }
    result['长江鲟监测分布'] = pd.DataFrame(yangtze_sturgeon)
    
    # 11. 增殖放流 (新增)
    restocking = {
        '省份': ['上海', '江苏', '浙江', '安徽', '江西', '河南', '湖北', '湖南', '重庆', '四川', '贵州', '云南', '陕西', '甘肃', '青海'],
        '放流量(亿尾)': [1.2, 5.9, 9.8, 2.5, 3.2, 0.3, 3.0, 6.2, 0.1, 8.9, 0.3, 0.3, 0.1, 0.2, 0.2]
    }
    result['增殖放流'] = pd.DataFrame(restocking)
    
    # 12. 重点保护物种 (新增详细)
    protected = {
        '物种': ['岩原鲤', '重口裂腹鱼', '胭脂鱼', '青石爬鮡', '长薄鳅', '圆口铜鱼', '多鳞白甲鱼', '鲈鲤'],
        '监测数量(尾)': [893, 311, 259, 151, 50, 34, 31, 16]
    }
    result['重点保护物种监测'] = pd.DataFrame(protected)
    
    return result

def save_to_excel(data_dict, excel_path):
    """保存到Excel文件"""
    # 如果文件已存在，读取现有sheet
    existing_sheets = {}
    if os.path.exists(excel_path):
        xls = pd.ExcelFile(excel_path)
        for name in xls.sheet_names:
            existing_sheets[name] = pd.read_excel(xls, sheet_name=name)
    
    # 合并新旧数据
    with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
        # 先写已有的sheet
        for name, df in existing_sheets.items():
            df.to_excel(writer, sheet_name=name, index=False)
        # 再写新增的sheet
        for name, df in data_dict.items():
            if name not in existing_sheets:
                df.to_excel(writer, sheet_name=name, index=False)
    
    print(f"数据已保存至: {excel_path}")
    print(f"总sheet数: {len(existing_sheets) + len([k for k in data_dict if k not in existing_sheets])}")

if __name__ == '__main__':
    data_dict = extract_key_dataframes({})
    save_to_excel(data_dict, EXCEL_PATH)
    
    # 验证
    xls = pd.ExcelFile(EXCEL_PATH)
    print("\n所有sheets:")
    for name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=name)
        print(f"  {name}: {df.shape}")
