"""
企业微信通知
"""

import requests
import json
from typing import List, Dict
from datetime import datetime


class WeChatNotifier:
    """企业微信通知器"""
    
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url
    
    def send(self, title: str, content: str, items: List[Dict] = None) -> bool:
        """发送通知"""
        try:
            # 构建消息内容
            message = f"## {title}\n\n{content}\n\n"
            
            if items:
                message += "### 热门内容：\n\n"
                for idx, item in enumerate(items[:10], 1):  # 最多显示10条
                    message += f"{idx}. [{item.get('title', '')}]({item.get('url', '')})\n"
                    message += f"   热度: {item.get('heat', 0)} | 平台: {item.get('platform', '')}\n\n"
            
            message += f"\n更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            
            # 企业微信Markdown格式
            data = {
                "msgtype": "markdown",
                "markdown": {
                    "content": message
                }
            }
            
            response = requests.post(
                self.webhook_url,
                json=data,
                timeout=10
            )
            
            response.raise_for_status()
            result = response.json()
            
            if result.get('errcode') == 0:
                return True
            else:
                print(f"企业微信推送失败: {result.get('errmsg')}")
                return False
        
        except Exception as e:
            print(f"企业微信推送错误: {e}")
            return False

