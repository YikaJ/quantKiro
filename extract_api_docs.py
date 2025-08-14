#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提取聚宽API文档内容的脚本
从HTML文件中提取API文档内容并更新对应的Markdown文件
"""

import re
import os
import sys
import argparse
from bs4 import BeautifulSoup
from pathlib import Path

def clean_text(text):
    """清理文本内容，去除多余的空白字符"""
    if not text:
        return ""
    return re.sub(r'\s+', ' ', text.strip())

def extract_code_content(element):
    """提取代码块内容"""
    if not element:
        return ""
    
    # 如果是pre标签，直接取文本
    if element.name == 'pre':
        code_element = element.find('code')
        if code_element:
            return code_element.get_text().strip()
        return element.get_text().strip()
    
    return element.get_text().strip()

def extract_list_content(ul_element):
    """提取列表内容"""
    if not ul_element:
        return []
    
    items = []
    for li in ul_element.find_all('li', recursive=False):
        text = clean_text(li.get_text())
        if text:
            items.append(f"* {text}")
    return items

def extract_ordered_list_content(ol_element):
    """提取有序列表内容"""
    if not ol_element:
        return []
    
    items = []
    for i, li in enumerate(ol_element.find_all('li', recursive=False), 1):
        text = clean_text(li.get_text())
        if text:
            items.append(f"{i}. {text}")
    return items

def extract_table_content(table_element):
    """提取表格内容"""
    if not table_element:
        return ""
    
    result = []
    
    # 提取表头
    thead = table_element.find('thead')
    if thead:
        header_row = thead.find('tr')
        if header_row:
            headers = [clean_text(th.get_text()) for th in header_row.find_all(['th', 'td'])]
            result.append(f"| {' | '.join(headers)} |")
            result.append(f"| {' | '.join(['---'] * len(headers))} |")
    
    # 提取表格内容
    tbody = table_element.find('tbody')
    if tbody:
        for row in tbody.find_all('tr'):
            cells = [clean_text(td.get_text()) for td in row.find_all(['td', 'th'])]
            if cells:
                result.append(f"| {' | '.join(cells)} |")
    
    return '\n'.join(result)

def extract_api_content(soup, api_id):
    """从HTML中提取指定API的内容"""
    # 找到目标标题（h2、h3或h4）
    target_title = soup.find(['h2', 'h3', 'h4'], id=api_id)
    if not target_title:
        return None
    
    api_content = {
        'title': clean_text(target_title.get_text()),
        'description': '',
        'sections': []
    }
    
    # 获取标题后的内容，直到遇到下一个同级或更高级别的标题
    current_section = None
    current = target_title.next_sibling
    max_iterations = 1000  # 防止死循环
    iteration_count = 0
    
    while current and iteration_count < max_iterations:
        iteration_count += 1
        
        # 如果遇到下一个h1、h2、h3、h4，停止
        if current.name in ['h1', 'h2', 'h3', 'h4']:
            break
            
        if current.name:
            # 检查是否是强调文本（作为小标题）
            if current.name == 'p':
                strong = current.find('strong')
                if strong:
                    # 找到一个新的小标题
                    section_title = clean_text(strong.get_text())
                    current_section = {
                        'title': section_title,
                        'content': []
                    }
                    api_content['sections'].append(current_section)
                    
                    # 如果这个段落还有其他内容（除了strong标签），也要提取
                    remaining_text = current.get_text().replace(strong.get_text(), '').strip()
                    if remaining_text:
                        current_section['content'].append({
                            'type': 'text',
                            'content': clean_text(remaining_text)
                        })
                else:
                    # 普通段落
                    text = clean_text(current.get_text())
                    if text:
                        if current_section:
                            current_section['content'].append({
                                'type': 'text', 
                                'content': text
                            })
                        else:
                            # 没有当前section的情况：
                            # 如果还没有描述，设为描述
                            # 如果已有描述，创建一个说明section
                            if not api_content['description']:
                                api_content['description'] = text
                            else:
                                # 创建说明section
                                if not any(s['title'] == '说明' for s in api_content['sections']):
                                    current_section = {
                                        'title': '说明',
                                        'content': []
                                    }
                                    api_content['sections'].append(current_section)
                                else:
                                    # 找到已有的说明section
                                    current_section = next(s for s in api_content['sections'] if s['title'] == '说明')
                                
                                current_section['content'].append({
                                    'type': 'text',
                                    'content': text
                                })
            
            elif current.name == 'pre':
                # 代码块
                code = extract_code_content(current)
                if code:
                    if current_section:
                        current_section['content'].append({
                            'type': 'code',
                            'content': code
                        })
                    else:
                        # 如果没有当前section，创建一个默认的示例section
                        current_section = {
                            'title': '示例',
                            'content': []
                        }
                        api_content['sections'].append(current_section)
                        current_section['content'].append({
                            'type': 'code',
                            'content': code
                        })
            
            elif current.name == 'ul':
                # 无序列表
                items = extract_list_content(current)
                if items and current_section:
                    current_section['content'].append({
                        'type': 'list',
                        'content': items
                    })
            
            elif current.name == 'ol':
                # 有序列表
                items = extract_ordered_list_content(current)
                if items and current_section:
                    current_section['content'].append({
                        'type': 'ordered_list',
                        'content': items
                    })
            
            elif current.name == 'table':
                # 表格 - 如果没有当前section，创建一个默认的参数section
                table_content = extract_table_content(current)
                if table_content:
                    if not current_section:
                        # 创建默认的参数section
                        current_section = {
                            'title': '参数',
                            'content': []
                        }
                        api_content['sections'].append(current_section)
                    
                    current_section['content'].append({
                        'type': 'table',
                        'content': table_content
                    })
        
        current = current.next_sibling
    
    return api_content

def generate_markdown_content(api_content):
    """根据提取的内容生成Markdown格式"""
    lines = [f"### {api_content['title']}"]
    
    if api_content['description']:
        lines.append(f"{api_content['description']}")
    
    # 处理所有sections
    for section in api_content['sections']:
        # 添加section标题
        lines.append(f"\n#### {section['title']}")
        
        # 处理section内容
        if not section['content']:
            lines.append("\n* TODO: 待补充")
        else:
            lines.append("")  # 添加空行
            
            for item in section['content']:
                if item['type'] == 'text':
                    lines.append(item['content'])
                elif item['type'] == 'code':
                    lines.append(f"\n```python\n{item['content']}\n```")
                elif item['type'] == 'list':
                    for list_item in item['content']:
                        lines.append(list_item)
                elif item['type'] == 'ordered_list':
                    for list_item in item['content']:
                        lines.append(list_item)
                elif item['type'] == 'table':
                    lines.append(item['content'])
                
                # 在不同类型的内容之间添加空行
                if item != section['content'][-1]:  # 不是最后一个元素
                    lines.append("")
    
    # 如果没有任何sections，添加默认结构
    if not api_content['sections']:
        lines.extend([
            "\n#### 调用方法",
            "\n```python\n# TODO: 待补充\n```",
            "\n#### 参数",
            "\n* TODO: 待补充",
            "\n#### 返回值", 
            "\n* TODO: 待补充",
            "\n#### 示例",
            "\n```python\n# TODO: 待补充\n```"
        ])
    
    return '\n'.join(lines)

def update_markdown_file(file_path, content):
    """更新Markdown文件内容"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✅ 已更新: {file_path}")
        return True
    except Exception as e:
        print(f"❌ 更新失败 {file_path}: {e}")
        return False

def main():
    """主函数"""
    # 设置命令行参数
    parser = argparse.ArgumentParser(description='提取聚宽API文档内容并生成Markdown文件')
    parser.add_argument('html_file', help='输入的HTML文件路径')
    parser.add_argument('-o', '--output', help='输出目录路径（可选，默认根据HTML文件名自动生成）')
    
    args = parser.parse_args()
    
    # HTML文件路径
    html_file = args.html_file
    
    # 确定输出目录
    if args.output:
        output_dir = args.output
    else:
        # 根据HTML文件名自动生成输出目录
        html_filename = Path(html_file).stem  # 获取不带扩展名的文件名
        base_dir = "/Users/yikazhu/code/quantKiro/docs"
        
        # 根据文件名映射到相应的目录
        dir_mapping = {
            'stockData': 'Stock/generated',
            'factor_values': 'factor_values/generated',
            'framework': 'framework/generated',
            'plateData': 'plateData/generated'
        }
        
        if html_filename in dir_mapping:
            output_dir = os.path.join(base_dir, dir_mapping[html_filename])
        else:
            # 默认输出目录
            output_dir = os.path.join(base_dir, f"{html_filename}/generated")
    
    print(f"📁 输入文件: {html_file}")
    print(f"📁 输出目录: {output_dir}")
    
    # 确保输出目录存在
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # 读取HTML文件
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except Exception as e:
        print(f"❌ 无法读取HTML文件: {e}")
        return
    
    # 解析HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # 查找所有的API标题（包括h2、h3和h4）
    h2_titles = soup.find_all('h2', id=True)
    h3_titles = soup.find_all('h3', id=True)
    h4_titles = soup.find_all('h4', id=True)
    all_titles = h2_titles + h3_titles + h4_titles
    
    success_count = 0
    total_count = 0
    
    for title_element in all_titles:
        api_id = title_element.get('id')
        api_title = clean_text(title_element.get_text())
        
        if not api_id or not api_title:
            continue
            
        total_count += 1
        print(f"\n🔄 处理API: {api_title}")
        
        # 提取API内容
        api_content = extract_api_content(soup, api_id)
        if not api_content:
            print(f"⚠️  无法提取内容: {api_title}")
            continue
        
        # 生成Markdown内容
        markdown_content = generate_markdown_content(api_content)
        
        # 确定输出文件路径
        # 清理文件名中的特殊字符
        safe_filename = api_title.replace('/', '_').replace('\\', '_').replace(':', '_').replace('*', '_').replace('?', '_').replace('"', '_').replace('<', '_').replace('>', '_').replace('|', '_')
        md_filename = f"{safe_filename}.md"
        md_file_path = os.path.join(output_dir, md_filename)
        
        # 更新文件
        if update_markdown_file(md_file_path, markdown_content):
            success_count += 1
    
    print(f"\n📊 处理完成: {success_count}/{total_count} 个API文档已更新")

if __name__ == "__main__":
    # 如果没有提供命令行参数，显示使用示例
    if len(sys.argv) == 1:
        print("📖 聚宽API文档提取工具")
        print("=" * 50)
        print("用法:")
        print("  python extract_api_docs.py <html_file> [-o output_dir]")
        print("\n示例:")
        print("  # 处理因子值文档")
        print("  python extract_api_docs.py docs/original/factor_values.html")
        print("  # 处理股票数据文档") 
        print("  python extract_api_docs.py docs/original/stockData.html")
        print("  # 指定输出目录")
        print("  python extract_api_docs.py docs/original/framework.html -o docs/custom_output")
        print("\n支持的HTML文件:")
        print("  - stockData.html     -> docs/Stock/generated/")
        print("  - factor_values.html -> docs/factor_values/generated/")
        print("  - framework.html     -> docs/framework/generated/")
        print("  - plateData.html     -> docs/plateData/generated/")
        sys.exit(0)
    
    main()
