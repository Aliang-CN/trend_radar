#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
简单测试 - 验证代码是否可以运行
"""

print("=" * 60)
print("AI短剧舆情监控系统 - 简单测试")
print("=" * 60)
print()

# 测试基本导入
print("1. 测试基本模块导入...")
try:
    import sys
    print(f"   ✓ Python版本: {sys.version.split()[0]}")
    
    import json
    print("   ✓ json模块")
    
    from pathlib import Path
    print("   ✓ pathlib模块")
    
    from datetime import datetime
    print("   ✓ datetime模块")
    
except Exception as e:
    print(f"   ✗ 导入失败: {e}")
    exit(1)

# 测试第三方库
print("\n2. 测试第三方库...")
missing = []
libs = {
    'yaml': 'pyyaml',
    'requests': 'requests',
    'bs4': 'beautifulsoup4',
    'pandas': 'pandas',
    'numpy': 'numpy',
    'jinja2': 'jinja2',
    'schedule': 'schedule',
}

for lib, name in libs.items():
    try:
        if lib == 'yaml':
            import yaml
        elif lib == 'bs4':
            from bs4 import BeautifulSoup
        else:
            __import__(lib)
        print(f"   ✓ {name}")
    except ImportError:
        print(f"   ✗ {name} (未安装)")
        missing.append(name)

if missing:
    print(f"\n缺少以下库: {', '.join(missing)}")
    print("请运行: pip install " + " ".join(missing))
    print("\n或使用国内镜像:")
    print("pip install " + " ".join(missing) + " -i https://pypi.tuna.tsinghua.edu.cn/simple")
    exit(1)

# 测试项目模块
print("\n3. 测试项目模块...")
try:
    from crawlers import BaseCrawler
    print("   ✓ crawlers模块")
    
    from analyzers import KeywordFilter
    print("   ✓ analyzers模块")
    
    from notifiers import WeChatNotifier
    print("   ✓ notifiers模块")
    
    from reports import HTMLReportGenerator
    print("   ✓ reports模块")
    
except Exception as e:
    print(f"   ✗ 项目模块导入失败: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# 测试配置文件
print("\n4. 测试配置文件...")
try:
    import yaml
    config_path = Path('config/config.yaml')
    if config_path.exists():
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        print(f"   ✓ 配置文件加载成功")
        print(f"     运行模式: {config.get('mode', 'unknown')}")
    else:
        print("   ✗ 配置文件不存在")
        print("     请复制 config/config.yaml.example 为 config/config.yaml")
        
    keywords_path = Path('config/ai_drama_keywords.txt')
    if keywords_path.exists():
        print("   ✓ 关键词文件存在")
    else:
        print("   ✗ 关键词文件不存在")
        
except Exception as e:
    print(f"   ✗ 配置文件测试失败: {e}")

# 测试核心功能
print("\n5. 测试核心功能...")
try:
    from analyzers import KeywordFilter, Ranker
    
    # 测试关键词筛选
    filter_obj = KeywordFilter("config/ai_drama_keywords.txt")
    test_items = [
        {'title': 'AI短剧制作', 'content': 'AI短剧相关内容', 'url': 'test', 'platform': 'test', 'rank': 1, 'heat': 100},
        {'title': '普通内容', 'content': '不相关内容', 'url': 'test', 'platform': 'test', 'rank': 2, 'heat': 50},
    ]
    filtered = filter_obj.filter(test_items)
    print(f"   ✓ 关键词筛选: {len(test_items)} -> {len(filtered)}")
    
    # 测试排序
    ranker = Ranker()
    ranked = ranker.rank(filtered)
    print(f"   ✓ 排序功能正常")
    
except Exception as e:
    print(f"   ✗ 核心功能测试失败: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("测试完成！")
print("=" * 60)
print("\n如果所有测试通过，可以运行主程序：")
print("  python main.py --once")
print("\n或使用批处理文件：")
print("  run.bat")

