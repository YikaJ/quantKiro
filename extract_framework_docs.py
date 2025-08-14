#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
提取聚宽框架API文档内容的脚本
从framework.html文件中提取API文档内容并更新对应的Markdown文件
"""

import re
import os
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
            items.append(f"- {text}")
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

def extract_api_function(section_element):
    """提取单个API函数的详细信息"""
    function_data = {
        'title': '',
        'description': '',
        'params': [],
        'returns': '',
        'examples': [],
        'notes': []
    }
    
    # 获取函数标题
    label_element = section_element.find('label')
    if label_element:
        function_data['title'] = clean_text(label_element.get_text())
    
    # 获取函数内容
    article_element = section_element.find('article')
    if not article_element:
        return function_data
    
    current_section = None
    
    for element in article_element.find_all(['p', 'pre', 'ul', 'ol', 'table', 'strong']):
        if element.name == 'p':
            # 检查是否包含强调文本作为小标题
            strong = element.find('strong')
            if strong:
                strong_text = clean_text(strong.get_text())
                if '参数' in strong_text:
                    current_section = 'params'
                elif '返回' in strong_text:
                    current_section = 'returns'
                elif '示例' in strong_text:
                    current_section = 'examples'
                elif '注意' in strong_text:
                    current_section = 'notes'
                else:
                    current_section = None
                
                # 获取除了strong标签外的剩余文本
                remaining_text = element.get_text().replace(strong.get_text(), '').strip()
                if remaining_text:
                    if current_section == 'returns':
                        function_data['returns'] = clean_text(remaining_text)
                    elif current_section == 'notes':
                        function_data['notes'].append(clean_text(remaining_text))
            else:
                # 普通段落
                text = clean_text(element.get_text())
                if text:
                    if not function_data['description'] and not current_section:
                        function_data['description'] = text
                    elif current_section == 'returns':
                        function_data['returns'] = text
                    elif current_section == 'notes':
                        function_data['notes'].append(text)
        
        elif element.name == 'pre':
            code = extract_code_content(element)
            if code and current_section == 'examples':
                function_data['examples'].append(code)
        
        elif element.name in ['ul', 'ol']:
            if current_section == 'params':
                items = extract_list_content(element)
                function_data['params'].extend(items)
            elif current_section == 'notes':
                items = extract_list_content(element)
                function_data['notes'].extend(items)
        
        elif element.name == 'table':
            if current_section == 'params':
                table_content = extract_table_content(element)
                if table_content:
                    function_data['params'].append(f"参数表格:\n{table_content}")
    
    return function_data

def generate_function_markdown(function_data):
    """生成单个函数的Markdown内容"""
    lines = [f"### {function_data['title']}\n"]
    
    # 添加描述
    if function_data['description']:
        lines.append(function_data['description'])
        lines.append("")
    
    # 添加参数
    if function_data['params']:
        lines.append("#### 参数\n")
        for param in function_data['params']:
            lines.append(param)
        lines.append("")
    
    # 添加返回值
    if function_data['returns']:
        lines.append("#### 返回值\n")
        lines.append(function_data['returns'])
        lines.append("")
    
    # 添加示例
    if function_data['examples']:
        lines.append("#### 示例\n")
        for example in function_data['examples']:
            lines.append(f"```python\n{example}\n```")
        lines.append("")
    
    # 添加注意事项
    if function_data['notes']:
        lines.append("#### 注意事项\n")
        for note in function_data['notes']:
            lines.append(note)
        lines.append("")
    
    return '\n'.join(lines)

def extract_section_content(soup, start_element, stop_at_h2=True):
    """从起始元素开始提取内容，直到遇到下一个h2标签"""
    content = {
        'text_sections': [],
        'code_sections': [],
        'lists': [],
        'tables': [],
        'functions': []
    }
    
    current = start_element.next_sibling
    max_iterations = 100  # 减少最大迭代次数
    iteration_count = 0
    
    while current and iteration_count < max_iterations:
        iteration_count += 1
        
        # 如果遇到下一个h2标签，结束
        if stop_at_h2 and current.name == 'h2':
            break
        
        # 如果遇到h3标签且stop_at_h2为False，也结束（避免递归死循环）
        if not stop_at_h2 and current.name in ['h2', 'h3']:
            break
            
        if current.name:
            if current.name == 'p':
                text = clean_text(current.get_text())
                if text:
                    content['text_sections'].append(text)
            
            elif current.name == 'pre':
                code = extract_code_content(current)
                if code:
                    content['code_sections'].append(code)
            
            elif current.name == 'ul':
                items = extract_list_content(current)
                if items:
                    content['lists'].append(items)
            
            elif current.name == 'ol':
                items = extract_list_content(current)
                if items:
                    content['lists'].append(items)
            
            elif current.name == 'table':
                table_content = extract_table_content(current)
                if table_content:
                    content['tables'].append(table_content)
            
            elif current.name == 'section':
                # 处理section中的API函数
                for group_div in current.find_all('div', class_='group'):
                    function_data = extract_api_function(group_div)
                    if function_data['title']:
                        content['functions'].append(function_data)
            
            elif current.name == 'h3' and stop_at_h2:
                # 只在处理h2章节时处理h3子标题，避免递归死循环
                h3_title = clean_text(current.get_text())
                content['text_sections'].append(f"## {h3_title}")
                
                # 简单提取h3后的内容，不再递归调用
                h3_current = current.next_sibling
                h3_iter_count = 0
                while h3_current and h3_iter_count < 50:  # 限制h3内容的迭代次数
                    h3_iter_count += 1
                    
                    if h3_current.name in ['h2', 'h3']:
                        break
                        
                    if h3_current.name == 'p':
                        h3_text = clean_text(h3_current.get_text())
                        if h3_text:
                            content['text_sections'].append(h3_text)
                    elif h3_current.name == 'pre':
                        h3_code = extract_code_content(h3_current)
                        if h3_code:
                            content['code_sections'].append(h3_code)
                    elif h3_current.name == 'ul':
                        h3_items = extract_list_content(h3_current)
                        if h3_items:
                            content['lists'].append(h3_items)
                    
                    h3_current = h3_current.next_sibling
        
        current = current.next_sibling
    
    return content

def generate_section_markdown(title, content):
    """根据提取的内容生成某个部分的Markdown格式"""
    lines = [f"# {title}\n"]
    
    # 添加文本内容
    for text in content['text_sections']:
        lines.append(text)
        lines.append("")
    
    # 添加代码块
    for code in content['code_sections']:
        lines.append(f"```python\n{code}\n```")
        lines.append("")
    
    # 添加列表
    for list_items in content['lists']:
        for item in list_items:
            lines.append(item)
        lines.append("")
    
    # 添加表格
    for table in content['tables']:
        lines.append(table)
        lines.append("")
    
    # 添加API函数
    for function_data in content['functions']:
        func_markdown = generate_function_markdown(function_data)
        lines.append(func_markdown)
        lines.append("")
    
    return '\n'.join(lines)

def main():
    """主函数"""
    # HTML文件路径
    html_file = "/Users/yikazhu/code/quantKiro/docs/original/framework.html"
    
    # 生成的Markdown文件目录
    output_dir = "/Users/yikazhu/code/quantKiro/docs/framework"
    
    # 确保输出目录存在
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # 检查HTML文件是否存在
    if not os.path.exists(html_file):
        print(f"❌ HTML文件不存在: {html_file}")
        print("请确保framework.html文件在正确的位置")
        return
    
    # 读取HTML文件
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        print("✅ 成功读取HTML文件")
        print(f"📄 文件大小: {len(html_content)} 字符")
    except Exception as e:
        print(f"❌ 无法读取HTML文件: {e}")
        return
    
    # 解析HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    print("✅ HTML解析完成")
    
    # 查找所有带id的h2标签
    h2_elements = soup.find_all('h2', id=True)
    print(f"📋 找到 {len(h2_elements)} 个带id的h2标签")
    
    if len(h2_elements) == 0:
        print("⚠️  未找到任何带id的h2标签，尝试查找所有h2标签...")
        all_h2 = soup.find_all('h2')
        print(f"📋 找到 {len(all_h2)} 个h2标签（包括无id的）")
        
        for i, h2 in enumerate(all_h2[:5]):
            title = clean_text(h2.get_text())
            h2_id = h2.get('id', 'NO_ID')
            print(f"  {i+1}. {title} (id: {h2_id})")
        
        # 如果没有带id的h2，使用所有h2
        h2_elements = all_h2
    
    success_count = 0
    
    # 处理每个h2标签
    for i, h2 in enumerate(h2_elements):
        section_title = clean_text(h2.get_text())
        section_id = h2.get('id', f'section_{i}')
        
        if not section_title:
            continue
            
        print(f"\n🔄 处理章节 {i+1}/{len(h2_elements)}: {section_title}")
        
        # 提取章节内容
        content = extract_section_content(soup, h2, stop_at_h2=True)
        
        # 统计内容
        total_items = (len(content['text_sections']) + len(content['code_sections']) + 
                      len(content['lists']) + len(content['tables']) + len(content['functions']))
        print(f"  📊 提取到 {total_items} 个内容项")
        
        # 生成Markdown内容
        markdown_content = generate_section_markdown(section_title, content)
        
        # 生成文件名
        safe_filename = re.sub(r'[^\w\s-]', '', section_title)
        safe_filename = re.sub(r'[-\s]+', '_', safe_filename)
        filename = f"{safe_filename}.md"
        
        # 写入文件
        file_path = os.path.join(output_dir, filename)
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(markdown_content)
            print(f"✅ 已生成: {filename} ({len(markdown_content)} 字符)")
            success_count += 1
        except Exception as e:
            print(f"❌ 生成失败 {filename}: {e}")
    
    print(f"\n📊 处理完成: {success_count}/{len(h2_elements)} 个文档已生成")
    
    # 生成目录文件
    generate_index_file(output_dir, h2_elements)

def generate_index_file(output_dir, h2_elements):
    """生成目录索引文件"""
    lines = [
        "# 聚宽框架API文档\n",
        "本目录包含从聚宽官方framework.html文件中提取的框架API文档。\n",
        "## 文档列表\n"
    ]
    
    for h2 in h2_elements:
        section_title = clean_text(h2.get_text())
        if section_title:
            safe_filename = re.sub(r'[^\w\s-]', '', section_title)
            safe_filename = re.sub(r'[-\s]+', '_', safe_filename)
            filename = f"{safe_filename}.md"
            lines.append(f"- [{section_title}]({filename})")
    
    lines.extend([
        "\n## 使用说明\n",
        "这些文档是从聚宽官方framework.html文件中自动提取的，包含了完整的API说明、参数描述和使用示例。\n",
        "### 文档特点",
        "- 📚 完整的API参考",
        "- 💡 丰富的代码示例", 
        "- 🔧 详细的参数说明",
        "- ⚠️ 重要的注意事项\n",
        "### 快速查找",
        "使用以下方式快速找到所需内容：",
        "1. 根据功能分类浏览上述文档列表",
        "2. 在具体文档中使用Ctrl+F搜索关键词",
        "3. 查看代码示例了解具体用法\n",
        "## 更新说明\n",
        "本文档会定期更新，以保持与聚宽官方API的同步。如发现文档有误或需要补充，请提交issue。\n",
        "## 相关资源\n",
        "- [聚宽官网](https://www.joinquant.com/)",
        "- [聚宽帮助中心](https://www.joinquant.com/help/api/help)",
        "- [聚宽社区](https://www.joinquant.com/community)"
    ])
    
    index_content = '\n'.join(lines)
    index_path = os.path.join(output_dir, "README.md")
    
    try:
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(index_content)
        print(f"✅ 已生成目录文件: {index_path}")
    except Exception as e:
        print(f"❌ 生成目录文件失败: {e}")

if __name__ == "__main__":
    print("🚀 开始提取聚宽框架文档...")
    print("=" * 60)
    main()
    print("=" * 60)
    print("✨ 提取完成!")
