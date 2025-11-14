"""
AI短剧舆情监控系统 - 主程序
"""

import yaml
import json
import schedule
import time
from pathlib import Path
from datetime import datetime
from typing import List, Dict

from crawlers import DouyinCrawler, BilibiliCrawler, WeiboCrawler, XiaohongshuCrawler
from analyzers import KeywordFilter, Ranker
from notifiers import (
    WeChatNotifier, FeishuNotifier, DingTalkNotifier,
    TelegramNotifier, EmailNotifier
)
from reports import HTMLReportGenerator


class AIDramaMonitor:
    """AI短剧舆情监控系统"""
    
    def __init__(self, config_file: str = "config/config.yaml"):
        try:
            self.config = self.load_config(config_file)
            self.keyword_filter = KeywordFilter("config/ai_drama_keywords.txt")
            self.ranker = Ranker(self.config.get('analysis', {}).get('weights', {}))
            self.report_generator = HTMLReportGenerator(
                self.config.get('output', {}).get('directory', 'output')
            )
            self.notifiers = self.init_notifiers()
            self.crawlers = self.init_crawlers()
            self.history_data = self.load_history()
        except Exception as e:
            print(f"初始化失败: {e}")
            import traceback
            traceback.print_exc()
            raise
    
    def load_config(self, config_file: str) -> Dict:
        """加载配置文件"""
        try:
            config_path = Path(config_file)
            if not config_path.exists():
                # 尝试使用示例配置文件
                example_path = Path(config_file + '.example')
                if example_path.exists():
                    print(f"警告: 配置文件不存在，使用示例配置: {example_path}")
                    config_path = example_path
                else:
                    raise FileNotFoundError(f"配置文件不存在: {config_file}")
            
            with open(config_path, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
                if config is None:
                    config = {}
                return config
        except Exception as e:
            print(f"加载配置文件失败: {e}")
            print("使用默认配置")
            return {}
    
    def init_crawlers(self) -> List:
        """初始化爬虫"""
        crawlers = []
        crawler_config = self.config.get('crawlers', {})
        
        # 可以根据配置启用/禁用特定爬虫
        crawlers.append(DouyinCrawler(crawler_config))
        crawlers.append(BilibiliCrawler(crawler_config))
        crawlers.append(WeiboCrawler(crawler_config))
        crawlers.append(XiaohongshuCrawler(crawler_config))
        
        return crawlers
    
    def init_notifiers(self) -> List:
        """初始化通知器"""
        notifiers = []
        notif_config = self.config.get('notifications', {})
        
        # 企业微信
        if notif_config.get('wechat', {}).get('enabled'):
            webhook = notif_config['wechat'].get('webhook_url')
            if webhook:
                notifiers.append(WeChatNotifier(webhook))
        
        # 飞书
        if notif_config.get('feishu', {}).get('enabled'):
            webhook = notif_config['feishu'].get('webhook_url')
            if webhook:
                notifiers.append(FeishuNotifier(webhook))
        
        # 钉钉
        if notif_config.get('dingtalk', {}).get('enabled'):
            webhook = notif_config['dingtalk'].get('webhook_url')
            secret = notif_config['dingtalk'].get('secret', '')
            if webhook:
                notifiers.append(DingTalkNotifier(webhook, secret))
        
        # Telegram
        if notif_config.get('telegram', {}).get('enabled'):
            bot_token = notif_config['telegram'].get('bot_token')
            chat_id = notif_config['telegram'].get('chat_id')
            if bot_token and chat_id:
                notifiers.append(TelegramNotifier(bot_token, chat_id))
        
        # 邮件
        if notif_config.get('email', {}).get('enabled'):
            email_config = notif_config['email']
            smtp_server = email_config.get('smtp_server')
            smtp_port = email_config.get('smtp_port', 587)
            sender_email = email_config.get('sender_email')
            sender_password = email_config.get('sender_password')
            receiver_emails = email_config.get('receiver_emails', [])
            
            if smtp_server and sender_email and sender_password and receiver_emails:
                notifiers.append(EmailNotifier(
                    smtp_server, smtp_port,
                    sender_email, sender_password,
                    receiver_emails
                ))
        
        return notifiers
    
    def load_history(self) -> List[Dict]:
        """加载历史数据"""
        output_dir = Path(self.config.get('output', {}).get('directory', 'output'))
        output_dir.mkdir(exist_ok=True)
        
        history_file = output_dir / 'history.json'
        if history_file.exists():
            try:
                with open(history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_history(self, items: List[Dict]):
        """保存历史数据"""
        output_dir = Path(self.config.get('output', {}).get('directory', 'output'))
        output_dir.mkdir(exist_ok=True)
        
        history_file = output_dir / 'history.json'
        with open(history_file, 'w', encoding='utf-8') as f:
            json.dump(items, f, ensure_ascii=False, indent=2)
    
    def crawl_all(self) -> List[Dict]:
        """爬取所有平台数据"""
        all_items = []
        
        print("开始爬取数据...")
        for crawler in self.crawlers:
            try:
                crawler_name = crawler.__class__.__name__.replace('Crawler', '')
                print(f"正在爬取 {crawler_name}...")
                items = crawler.crawl_trending()
                if items:
                    all_items.extend(items)
                    print(f"  - 获取 {len(items)} 条数据")
                else:
                    print(f"  - 未获取到数据（可能是平台限制或网络问题）")
            except Exception as e:
                print(f"  - 爬取失败: {e}")
                import traceback
                traceback.print_exc()
        
        print(f"共获取 {len(all_items)} 条原始数据")
        return all_items
    
    def filter_and_rank(self, items: List[Dict]) -> List[Dict]:
        """筛选和排序"""
        # 关键词筛选
        filtered_items = self.keyword_filter.filter(items)
        print(f"关键词筛选后剩余 {len(filtered_items)} 条")
        
        # 过滤低热度内容
        min_heat = self.config.get('analysis', {}).get('min_heat_threshold', 10)
        filtered_items = [item for item in filtered_items if item.get('heat', 0) >= min_heat]
        print(f"热度过滤后剩余 {len(filtered_items)} 条")
        
        # 排序
        ranked_items = self.ranker.rank(filtered_items)
        
        # 限制返回数量
        max_results = self.config.get('analysis', {}).get('max_results', 50)
        ranked_items = ranked_items[:max_results]
        
        return ranked_items
    
    def get_new_items(self, current_items: List[Dict]) -> List[Dict]:
        """获取新增内容（增量模式）"""
        if not self.history_data:
            return current_items
        
        # 基于URL去重
        history_urls = {item.get('url', '') for item in self.history_data}
        new_items = [item for item in current_items if item.get('url', '') not in history_urls]
        
        return new_items
    
    def should_push(self) -> bool:
        """判断是否应该推送（时间窗口控制）"""
        time_window = self.config.get('push_time_window', {})
        if not time_window.get('enabled', False):
            return True
        
        current_hour = datetime.now().hour
        start_hour = time_window.get('start_hour', 8)
        end_hour = time_window.get('end_hour', 22)
        
        return start_hour <= current_hour <= end_hour
    
    def send_notifications(self, title: str, content: str, items: List[Dict]):
        """发送通知"""
        if not self.should_push():
            print("当前不在推送时间窗口内，跳过推送")
            return
        
        if not self.notifiers:
            print("未配置任何通知渠道")
            return
        
        print(f"开始发送通知到 {len(self.notifiers)} 个渠道...")
        for notifier in self.notifiers:
            try:
                notifier.send(title, content, items)
                print(f"  - {notifier.__class__.__name__} 推送成功")
            except Exception as e:
                print(f"  - {notifier.__class__.__name__} 推送失败: {e}")
    
    def run(self):
        """运行一次监控"""
        print(f"\n{'='*60}")
        print(f"AI短剧舆情监控 - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*60}\n")
        
        # 爬取数据
        all_items = self.crawl_all()
        
        if not all_items:
            print("未获取到任何数据")
            return
        
        # 筛选和排序
        ranked_items = self.filter_and_rank(all_items)
        
        if not ranked_items:
            print("筛选后无符合条件的内容")
            return
        
        # 根据模式处理
        mode = self.config.get('mode', 'daily')
        
        if mode == 'incremental':
            # 增量模式：只处理新增内容
            items_to_process = self.get_new_items(ranked_items)
            if not items_to_process:
                print("无新增内容")
                return
            print(f"增量模式：发现 {len(items_to_process)} 条新增内容")
        else:
            items_to_process = ranked_items
        
        # 生成报告
        if self.config.get('output', {}).get('generate_html', True):
            try:
                report_path = self.report_generator.generate(
                    items_to_process,
                    f"AI短剧舆情监控报告 - {datetime.now().strftime('%Y-%m-%d')}"
                )
            except Exception as e:
                print(f"生成报告失败: {e}")
                import traceback
                traceback.print_exc()
        
        # 发送通知
        title = f"AI短剧舆情监控 - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        content = f"共发现 {len(items_to_process)} 条相关内容"
        
        self.send_notifications(title, content, items_to_process)
        
        # 更新历史数据
        self.history_data = ranked_items
        self.save_history(ranked_items)
        
        print(f"\n监控完成！处理了 {len(items_to_process)} 条内容\n")
    
    def start_scheduler(self):
        """启动定时任务"""
        mode = self.config.get('mode', 'daily')
        
        if mode == 'daily':
            # 每日汇总：每天8点、12点、18点运行
            schedule.every().day.at("08:00").do(self.run)
            schedule.every().day.at("12:00").do(self.run)
            schedule.every().day.at("18:00").do(self.run)
        elif mode == 'current':
            # 当前榜单：每小时运行
            schedule.every().hour.do(self.run)
        elif mode == 'incremental':
            # 增量监控：每30分钟运行
            schedule.every(30).minutes.do(self.run)
        
        print("定时任务已启动，等待执行...")
        print(f"运行模式: {mode}")
        
        # 立即运行一次
        self.run()
        
        # 循环执行
        while True:
            schedule.run_pending()
            time.sleep(60)


def main():
    """主函数"""
    import sys
    
    try:
        monitor = AIDramaMonitor()
        
        if len(sys.argv) > 1 and sys.argv[1] == '--once':
            # 单次运行模式
            monitor.run()
        else:
            # 定时运行模式
            monitor.start_scheduler()
    
    except KeyboardInterrupt:
        print("\n程序已停止")
    except Exception as e:
        print(f"程序错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()

