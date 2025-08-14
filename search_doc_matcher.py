#!/usr/bin/env python3
"""
聚宽API搜索结果处理器
根据搜索结果的moduleName和title，找到对应的本地文档文件
"""

import json
import os
import re
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import urllib.parse
import requests


class JoinQuantDocMatcher:
    def __init__(self, docs_dir: str = "docs"):
        """
        初始化文档匹配器
        
        Args:
            docs_dir: 文档目录路径
        """
        self.docs_dir = Path(docs_dir)
        self.module_mapping = {
            "Stock": "Stock/generated",
            "plateData": "plateData",
            "Future": "Future",  # 如果有期货相关文档
            "macroData": "macroData",  # 如果有宏观数据文档
            "factor_values": "factor_values"  # 如果有因子相关文档
        }
        
    def fetch_search_results(self, search_word: str) -> Dict:
        """
        从聚宽API获取搜索结果
        
        Args:
            search_word: 搜索关键词
            
        Returns:
            搜索结果的JSON数据
        """
        # URL编码搜索词
        encoded_word = urllib.parse.quote(search_word)
        url = f"https://www.joinquant.com/help/api/search?word={encoded_word}"
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"获取搜索结果失败: {e}")
            return {}
    
    def normalize_title(self, title: str) -> str:
        """
        标准化标题，移除高亮标记等特殊字符
        
        Args:
            title: 原始标题
            
        Returns:
            标准化后的标题
        """
        # 移除高亮标记 ^^hl(...)
        title = re.sub(r'\^\^hl\((.*?)\)', r'\1', title)
        # 移除其他可能的特殊字符
        title = title.strip()
        return title
    
    def find_matching_doc(self, module_name: str, title: str) -> Optional[Path]:
        """
        根据模块名和标题找到对应的文档文件
        
        Args:
            module_name: 模块名称
            title: 文档标题
            
        Returns:
            匹配的文档文件路径，如果找不到则返回None
        """
        # 标准化标题
        normalized_title = self.normalize_title(title)
        
        # 获取模块对应的目录
        module_dir = self.module_mapping.get(module_name)
        if not module_dir:
            return None
            
        doc_path = self.docs_dir / module_dir
        if not doc_path.exists():
            return None
        
        # 尝试直接匹配文件名
        target_file = doc_path / f"{normalized_title}.md"
        if target_file.exists():
            return target_file
        
        # 如果直接匹配失败，尝试模糊匹配
        for file_path in doc_path.glob("*.md"):
            file_title = file_path.stem
            # 简单的模糊匹配：检查标题的关键词是否在文件名中
            if self._fuzzy_match(normalized_title, file_title):
                return file_path
        
        return None
    
    def _fuzzy_match(self, search_title: str, file_title: str) -> bool:
        """
        模糊匹配标题
        
        Args:
            search_title: 搜索的标题
            file_title: 文件标题
            
        Returns:
            是否匹配
        """
        # 移除常见的停用词和标点
        stop_words = ["获取", "查询", "数据", "信息", "的", "和", "或", "与"]
        
        # 提取关键词
        search_keywords = [word for word in re.findall(r'[\u4e00-\u9fff]+', search_title) 
                          if word not in stop_words and len(word) > 1]
        
        # 检查是否有足够的关键词匹配
        match_count = sum(1 for keyword in search_keywords if keyword in file_title)
        return match_count >= max(1, len(search_keywords) // 2)
    
    def process_search_results(self, search_data: Dict) -> List[Dict]:
        """
        处理搜索结果，找到对应的本地文档
        
        Args:
            search_data: 搜索结果数据
            
        Returns:
            处理结果列表
        """
        results = []
        
        if "data" not in search_data or "list" not in search_data["data"]:
            return results
        
        for item in search_data["data"]["list"]:
            module_name = item.get("moduleName", "")
            title = item.get("title", "")
            help_doc_id = item.get("helpDocId", "")
            content = item.get("content", "")
            
            # 查找对应的本地文档
            local_doc = self.find_matching_doc(module_name, title)
            
            result = {
                "原始信息": {
                    "模块名": module_name,
                    "标题": title,
                    "帮助文档ID": help_doc_id,
                    "内容摘要": content[:100] + "..." if len(content) > 100 else content
                },
                "标准化标题": self.normalize_title(title),
                "本地文档路径": str(local_doc) if local_doc else None,
                "文档存在": local_doc is not None and local_doc.exists()
            }
            
            results.append(result)
        
        return results
    
    def generate_report(self, results: List[Dict]) -> str:
        """
        生成处理报告
        
        Args:
            results: 处理结果列表
            
        Returns:
            格式化的报告字符串
        """
        report = ["聚宽API搜索结果处理报告", "=" * 50, ""]
        
        total_count = len(results)
        found_count = sum(1 for r in results if r["文档存在"])
        
        report.extend([
            f"总搜索结果数: {total_count}",
            f"找到本地文档数: {found_count}",
            f"匹配率: {found_count/total_count*100:.1f}%" if total_count > 0 else "匹配率: 0%",
            "",
            "详细结果:",
            "-" * 30
        ])
        
        for i, result in enumerate(results, 1):
            report.append(f"\n{i}. {result['原始信息']['标题']}")
            report.append(f"   模块: {result['原始信息']['模块名']}")
            report.append(f"   标准化标题: {result['标准化标题']}")
            
            if result["文档存在"]:
                report.append(f"   ✓ 本地文档: {result['本地文档路径']}")
            else:
                report.append("   ✗ 未找到本地文档")
                
            if result['原始信息']['内容摘要']:
                report.append(f"   摘要: {result['原始信息']['内容摘要']}")
        
        return "\n".join(report)


def main():
    """主函数示例"""
    # 使用示例数据（来自searchData.json）
    sample_data_path = "docs/original/searchData.json"
    
    if os.path.exists(sample_data_path):
        with open(sample_data_path, 'r', encoding='utf-8') as f:
            search_data = json.load(f)
    else:
        # 如果没有示例数据，可以从API获取
        matcher = JoinQuantDocMatcher()
        search_data = matcher.fetch_search_results("股票龙虎榜")
    
    # 创建匹配器并处理结果
    matcher = JoinQuantDocMatcher()
    results = matcher.process_search_results(search_data)
    
    # 生成并打印报告
    report = matcher.generate_report(results)
    print(report)
    
    # 保存结果到文件
    output_file = "search_results_analysis.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"\n详细结果已保存到: {output_file}")


if __name__ == "__main__":
    main()
