#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
运行框架文档提取脚本
"""

import subprocess
import sys
import os

def main():
    """运行提取脚本"""
    script_path = "/Users/yikazhu/code/quantKiro/extract_framework_docs.py"
    
    if not os.path.exists(script_path):
        print(f"❌ 脚本文件不存在: {script_path}")
        return
    
    print("🚀 开始提取聚宽框架文档...")
    print("=" * 50)
    
    try:
        # 运行提取脚本
        result = subprocess.run([sys.executable, script_path], 
                              capture_output=True, 
                              text=True, 
                              encoding='utf-8')
        
        # 打印输出
        if result.stdout:
            print(result.stdout)
        
        if result.stderr:
            print("错误信息:")
            print(result.stderr)
        
        if result.returncode == 0:
            print("\n🎉 文档提取完成！")
        else:
            print(f"\n❌ 提取失败，退出码: {result.returncode}")
            
    except Exception as e:
        print(f"❌ 运行脚本时出错: {e}")

if __name__ == "__main__":
    main()
