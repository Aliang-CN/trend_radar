"""
使用示例 - 演示如何使用AI短剧舆情监控系统
"""

from main import AIDramaMonitor

def example_single_run():
    """示例：单次运行"""
    print("=" * 60)
    print("示例：单次运行监控")
    print("=" * 60)
    
    # 创建监控实例
    monitor = AIDramaMonitor("config/config.yaml")
    
    # 运行一次
    monitor.run()

def example_custom_keywords():
    """示例：自定义关键词筛选"""
    from analyzers import KeywordFilter
    
    # 创建关键词筛选器
    keyword_filter = KeywordFilter("config/ai_drama_keywords.txt")
    
    # 测试数据
    test_items = [
        {
            'title': 'AI短剧制作新突破',
            'content': '最新AI技术应用于短剧制作，效果惊人',
            'url': 'https://example.com/1',
            'platform': 'weibo',
            'rank': 1,
            'heat': 1000,
        },
        {
            'title': '微短剧市场分析',
            'content': '微短剧行业发展趋势报告',
            'url': 'https://example.com/2',
            'platform': 'bilibili',
            'rank': 2,
            'heat': 800,
        },
        {
            'title': '普通广告内容',
            'content': '这是一条广告，不相关',
            'url': 'https://example.com/3',
            'platform': 'douyin',
            'rank': 3,
            'heat': 500,
        },
    ]
    
    # 筛选
    filtered = keyword_filter.filter(test_items)
    
    print(f"原始数据: {len(test_items)} 条")
    print(f"筛选后: {len(filtered)} 条")
    for item in filtered:
        print(f"  - {item['title']} (匹配关键词: {item.get('matched_keywords', [])})")

def example_custom_ranker():
    """示例：自定义排序"""
    from analyzers import Ranker
    
    # 创建排序器（自定义权重）
    ranker = Ranker({
        'rank': 0.5,
        'frequency': 0.4,
        'heat': 0.1,
    })
    
    # 测试数据
    test_items = [
        {'rank': 1, 'keyword_score': 2, 'heat': 1000},
        {'rank': 2, 'keyword_score': 3, 'heat': 800},
        {'rank': 3, 'keyword_score': 1, 'heat': 1200},
    ]
    
    # 排序
    ranked = ranker.rank(test_items)
    
    print("排序结果:")
    for idx, item in enumerate(ranked, 1):
        print(f"{idx}. 排名:{item['rank']} 关键词得分:{item['keyword_score']} "
              f"热度:{item['heat']} 综合得分:{item['total_score']:.3f}")

def example_notification():
    """示例：发送通知（需要配置）"""
    from notifiers import WeChatNotifier
    
    # 注意：需要先配置webhook_url
    # notifier = WeChatNotifier("YOUR_WEBHOOK_URL")
    
    # 测试数据
    items = [
        {
            'title': 'AI短剧新趋势',
            'url': 'https://example.com',
            'heat': 1000,
            'platform': 'weibo',
        }
    ]
    
    # 发送通知
    # notifier.send("AI短剧舆情监控", "发现1条相关内容", items)
    print("通知功能需要配置webhook_url才能使用")

if __name__ == '__main__':
    print("AI短剧舆情监控系统 - 使用示例\n")
    
    # 运行示例
    # example_single_run()
    # example_custom_keywords()
    # example_custom_ranker()
    # example_notification()
    
    print("请取消注释上面的示例函数来运行")

