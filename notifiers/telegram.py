"""
Telegram通知
"""

import requests
from typing import List, Dict
from datetime import datetime


class TelegramNotifier:
    """Telegram通知器"""
    
    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.api_url = f"https://api.telegram.org/bot{bot_token}"
    
    def send(self, title: str, content: str, items: List[Dict] = None) -> bool:
        """发送通知"""
        try:
            # 构建消息内容
            message = f"*{title}*\n\n{content}\n\n"
            
            if items:
                message += "*热门内容：*\n"
                for idx, item in enumerate(items[:10], 1):
                    message += f"{idx}. [{item.get('title', '')}]({item.get('url', '')})\n"
                    message += f"   热度: {item.get('heat', 0)} | 平台: {item.get('platform', '')}\n\n"
            
            message += f"\n更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            
            url = f"{self.api_url}/sendMessage"
            data = {
                "chat_id": self.chat_id,
                "text": message,
                "parse_mode": "Markdown",
                "disable_web_page_preview": False
            }
            
            response = requests.post(url, json=data, timeout=10)
            response.raise_for_status()
            result = response.json()
            
            if result.get('ok'):
                return True
            else:
                print(f"Telegram推送失败: {result.get('description')}")
                return False
        
        except Exception as e:
            print(f"Telegram推送错误: {e}")
            return False

