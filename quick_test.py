"""
快速测试脚本 - 验证核心功能
"""

print("=" * 60)
print("AI短剧舆情监控系统 - 快速测试")
print("=" * 60)
print()

# 测试1: 检查配置文件
print("1. 检查配置文件...")
try:
    import yaml
    with open('config/config.yaml', 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    print(f"   ✓ 配置文件加载成功")
    print(f"   运行模式: {config.get('mode', 'unknown')}")
except Exception as e:
    print(f"   ✗ 配置文件加载失败: {e}")
    exit(1)

# 测试2: 检查关键词文件
print("\n2. 检查关键词文件...")
try:
    from analyzers import KeywordFilter
    filter_obj = KeywordFilter("config/ai_drama_keywords.txt")
    print(f"   ✓ 关键词文件加载成功")
    print(f"   普通关键词: {len(filter_obj.normal_keywords)} 个")
    print(f"   必须关键词: {len(filter_obj.required_keywords)} 个")
    print(f"   过滤关键词: {len(filter_obj.excluded_keywords)} 个")
except Exception as e:
    print(f"   ✗ 关键词文件加载失败: {e}")
    exit(1)

# 测试3: 测试关键词筛选
print("\n3. 测试关键词筛选...")
try:
    test_items = [
        {
            'title': 'AI短剧制作新突破',
            'content': '最新AI技术应用于短剧制作',
            'url': 'https://example.com/1',
            'platform': 'weibo',
            'rank': 1,
            'heat': 1000,
        },
        {
            'title': '普通广告内容',
            'content': '这是一条广告，不相关',
            'url': 'https://example.com/2',
            'platform': 'douyin',
            'rank': 2,
            'heat': 500,
        },
    ]
    
    filtered = filter_obj.filter(test_items)
    print(f"   ✓ 筛选测试成功")
    print(f"   原始数据: {len(test_items)} 条")
    print(f"   筛选后: {len(filtered)} 条")
    for item in filtered:
        print(f"     - {item['title']}")
except Exception as e:
    print(f"   ✗ 筛选测试失败: {e}")
    import traceback
    traceback.print_exc()

# 测试4: 测试排序功能
print("\n4. 测试排序功能...")
try:
    from analyzers import Ranker
    ranker = Ranker()
    test_items = [
        {'rank': 1, 'keyword_score': 2, 'heat': 1000},
        {'rank': 2, 'keyword_score': 3, 'heat': 800},
        {'rank': 3, 'keyword_score': 1, 'heat': 1200},
    ]
    ranked = ranker.rank(test_items)
    print(f"   ✓ 排序测试成功")
    for idx, item in enumerate(ranked, 1):
        print(f"     {idx}. 排名:{item['rank']} 得分:{item['total_score']:.3f}")
except Exception as e:
    print(f"   ✗ 排序测试失败: {e}")
    import traceback
    traceback.print_exc()

# 测试5: 检查爬虫模块
print("\n5. 检查爬虫模块...")
try:
    from crawlers import BaseCrawler, DouyinCrawler, BilibiliCrawler
    print(f"   ✓ 爬虫模块加载成功")
except Exception as e:
    print(f"   ✗ 爬虫模块加载失败: {e}")

# 测试6: 检查通知模块
print("\n6. 检查通知模块...")
try:
    from notifiers import WeChatNotifier, FeishuNotifier
    print(f"   ✓ 通知模块加载成功")
except Exception as e:
    print(f"   ✗ 通知模块加载失败: {e}")

# 测试7: 检查报告生成模块
print("\n7. 检查报告生成模块...")
try:
    from reports import HTMLReportGenerator
    print(f"   ✓ 报告生成模块加载成功")
except Exception as e:
    print(f"   ✗ 报告生成模块加载失败: {e}")

print("\n" + "=" * 60)
print("测试完成！如果所有测试通过，可以运行主程序：")
print("python main.py --once")
print("=" * 60)

