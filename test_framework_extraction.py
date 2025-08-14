#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试框架文档提取脚本
"""

import os
import sys
from bs4 import BeautifulSoup

def test_html_structure():
    """测试HTML文件结构"""
    html_file = "/Users/yikazhu/code/quantKiro/docs/original/framework.html"
    
    if not os.path.exists(html_file):
        print(f"❌ HTML文件不存在: {html_file}")
        return False
    
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # 查找所有h2标签
        h2_elements = soup.find_all('h2', id=True)
        print(f"✅ 找到 {len(h2_elements)} 个带id的h2标签:")
        
        for i, h2 in enumerate(h2_elements[:10]):  # 只显示前10个
            title = h2.get_text().strip()
            h2_id = h2.get('id')
            print(f"  {i+1}. {title} (id: {h2_id})")
        
        if len(h2_elements) > 10:
            print(f"  ... 还有 {len(h2_elements) - 10} 个")
        
        # 测试提取一个章节的内容
        if h2_elements:
            test_h2 = h2_elements[0]
            print(f"\n🔍 测试提取章节: {test_h2.get_text().strip()}")
            
            # 简单测试内容提取
            current = test_h2.next_sibling
            content_count = 0
            while current and current.name != 'h2' and content_count < 5:
                if current.name in ['p', 'pre', 'ul', 'ol', 'table', 'section']:
                    content_count += 1
                    print(f"  - 找到内容元素: {current.name}")
                current = current.next_sibling
            
            print(f"  总共找到 {content_count} 个内容元素")
        
        return True
        
    except Exception as e:
        print(f"❌ 解析HTML文件时出错: {e}")
        return False

def run_extraction_test():
    """运行提取脚本测试"""
    print("\n🚀 开始运行提取脚本...")
    
    # 导入提取脚本
    try:
        sys.path.append('/Users/yikazhu/code/quantKiro')
        from extract_framework_docs import main as extract_main
        
        # 运行提取脚本
        extract_main()
        return True
        
    except Exception as e:
        print(f"❌ 运行提取脚本时出错: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """主测试函数"""
    print("🧪 开始测试框架文档提取...")
    print("=" * 50)
    
    # 测试HTML结构
    if not test_html_structure():
        return
    
    # 运行提取测试
    if not run_extraction_test():
        return
    
    print("\n" + "=" * 50)
    print("✅ 测试完成!")

if __name__ == "__main__":
    main()
