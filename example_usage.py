#!/usr/bin/env python3
"""
使用示例：如何使用聚宽API搜索结果处理器
"""

from search_doc_matcher import JoinQuantDocMatcher
import json
import requests
import urllib.parse


def fetch_search_results(search_word):
    """
    从聚宽API获取搜索结果
    
    Args:
        search_word: 搜索关键词
        
    Returns:
        dict: API返回的搜索结果
    """
    base_url = "https://www.joinquant.com/help/api/search"
    encoded_word = urllib.parse.quote(search_word)
    url = f"{base_url}?word={encoded_word}"
    
    try:
        print(f"正在访问API: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # 解析JSON响应
        search_data = response.json()
        print(f"获取到 {len(search_data)} 条搜索结果")
        return search_data
        
    except requests.RequestException as e:
        print(f"API请求失败: {e}")
        return []
    except json.JSONDecodeError as e:
        print(f"JSON解析失败: {e}")
        return []


def example_usage():
    """使用示例"""
    print("=== 聚宽API搜索结果处理器使用示例 ===\n")
    
    # 1. 创建匹配器实例
    matcher = JoinQuantDocMatcher()
    
    # 2. 从API获取搜索结果
    print("1. 从聚宽API获取搜索结果...")
    search_word = "负债情况"  # 默认搜索词
    search_data = fetch_search_results(search_word)
    
    if not search_data:
        print("未能获取搜索结果，程序退出")
        return
    
    # 3. 处理搜索结果
    print("2. 处理搜索结果并匹配本地文档...")
    results = matcher.process_search_results(search_data)
    
    # 4. 生成报告
    print("3. 生成处理报告...")
    report = matcher.generate_report(results)
    print(report)
    
    # 5. 展示特定用例：查找龙虎榜相关文档
    print("\n=== 特定用例：查找龙虎榜相关文档 ===")
    longhubang_docs = [r for r in results if "龙虎榜" in r["标准化标题"]]
    
    for doc in longhubang_docs:
        print(f"\n标题: {doc['标准化标题']}")
        print(f"模块: {doc['原始信息']['模块名']}")
        if doc["文档存在"]:
            print(f"✓ 本地文档: {doc['本地文档路径']}")
            # 读取文档内容预览
            try:
                with open(doc['本地文档路径'], 'r', encoding='utf-8') as f:
                    content = f.read()[:200]
                    print(f"内容预览: {content}...")
            except Exception as e:
                print(f"读取文档失败: {e}")
        else:
            print("✗ 未找到本地文档")
    
    # 6. 统计信息
    print(f"\n=== 统计信息 ===")
    total = len(results)
    found = sum(1 for r in results if r["文档存在"])
    missing = total - found
    
    print(f"总文档数: {total}")
    print(f"已匹配: {found}")
    print(f"未匹配: {missing}")
    print(f"匹配率: {found/total*100:.1f}%")
    
    # 7. 列出未匹配的文档
    print(f"\n=== 未匹配的文档 ===")
    missing_docs = [r for r in results if not r["文档存在"]]
    for doc in missing_docs:
        print(f"- {doc['原始信息']['模块名']}: {doc['标准化标题']}")


def test_specific_search():
    """测试特定搜索功能"""
    print("\n=== 测试特定搜索 ===")
    
    matcher = JoinQuantDocMatcher()
    
    # 测试数据
    test_cases = [
        {"moduleName": "Stock", "title": "获取龙虎榜数据"},
        {"moduleName": "Stock", "title": "查询股票所属行业"},
        {"moduleName": "Future", "title": "获取期货数据"},  # 这个应该找不到
        {"moduleName": "Stock", "title": "股票简称变更情况"},
    ]
    
    print("测试单个文档匹配:")
    for case in test_cases:
        module = case["moduleName"]
        title = case["title"]
        doc_path = matcher.find_matching_doc(module, title)
        
        print(f"\n模块: {module}")
        print(f"标题: {title}")
        if doc_path and doc_path.exists():
            print(f"✓ 找到: {doc_path}")
        else:
            print("✗ 未找到")


def test_multiple_searches():
    """测试多个搜索词"""
    print("\n=== 测试多个搜索词 ===")
    
    matcher = JoinQuantDocMatcher()
    
    test_words = ["龙虎榜", "股票行业", "财务数据", "基金净值"]
    
    for word in test_words:
        print(f"\n搜索词: {word}")
        search_data = fetch_search_results(word)
        
        if search_data:
            results = matcher.process_search_results(search_data)
            found = sum(1 for r in results if r["文档存在"])
            print(f"找到 {len(results)} 个结果，其中 {found} 个有本地文档")
        else:
            print("未获取到结果")


if __name__ == "__main__":
    example_usage()
    test_specific_search()
    test_multiple_searches()
