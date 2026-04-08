#!/usr/bin/env python3
"""
财报PDF关键数据提取工具
用法：python3 extract_pdf.py report.pdf
"""
import sys
import pdfplumber

KEYWORDS = [
    'ROE', '净资产收益率', '加权平均净资产收益率',
    '每股', '分红', '股息', '派息', '净利润',
    '自由现金流', '资产负债', '毛利率', '现金流',
    'EPS', '基本每股收益', '不良贷款', '拨备覆盖',
    '净息差', 'NIM', '资本充足率', 'EBITDA',
]

def extract(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        print(f"📄 总页数: {len(pdf.pages)}\n")
        print("=== 封面/目录（前5页）===")
        for i in range(min(5, len(pdf.pages))):
            t = pdf.pages[i].extract_text() or ''
            if t.strip():
                print(f"--- 第{i+1}页 ---\n{t[:800]}\n")
        print("\n=== 关键财务数据页面 ===")
        found = {}
        for i, page in enumerate(pdf.pages):
            t = page.extract_text() or ''
            hits = [kw for kw in KEYWORDS if kw in t]
            if hits:
                found[i+1] = {'hits': hits, 'text': t}
        for pg, info in sorted(found.items(), key=lambda x: len(x[1]['hits']), reverse=True)[:15]:
            print(f"\n第{pg}页  命中：{info['hits']}")
            print(info['text'][:2000])
            print("-" * 60)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("用法：python3 extract_pdf.py report.pdf")
        sys.exit(1)
    extract(sys.argv[1])
