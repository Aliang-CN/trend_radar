"""
飞书通知
"""

import requests
import json
from typing import List, Dict
from datetime import datetime


class FeishuNotifier:
    """飞书通知器"""
    
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url
    
    def send(self, title: str, content: str, items: List[Dict] = None) -> bool:
        """发送通知"""
        try:
            # 构建消息内容
            elements = [
                {
                    "tag": "div",
                    "text": {
                        "content": f"**{title}**\n{content}",
                        "tag": "lark_md"
                    }
                }
            ]
            
            if items:
                items_text = "\n".join([
                    f"{idx}. [{item.get('title', '')}]({item.get('url', '')}) - 热度: {item.get('heat', 0)}"
                    for idx, item in enumerate(items[:10], 1)
                ])
                elements.append({
                    "tag": "div",
                    "text": {
                        "content": f"**热门内容：**\n{items_text}",
                        "tag": "lark_md"
                    }
                })
            
            elements.append({
                "tag": "div",
                "text": {
                    "content": f"更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
                    "tag": "lark_md"
                }
            })
            
            data = {
                "msg_type": "interactive",
                "card": {
                    "config": {
                        "wide_screen_mode": True
                    },
                    "elements": elements
                }
            }
            
            response = requests.post(
                self.webhook_url,
                json=data,
                timeout=10
            )
            
            response.raise_for_status()
            result = response.json()
            
            if result.get('code') == 0:
                return True
            else:
                print(f"飞书推送失败: {result.get('msg')}")
                return False
        
        except Exception as e:
            print(f"飞书推送错误: {e}")
            return False

