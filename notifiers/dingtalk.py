"""
钉钉通知
"""

import requests
import json
import hmac
import hashlib
import base64
import urllib.parse
import time
from typing import List, Dict
from datetime import datetime


class DingTalkNotifier:
    """钉钉通知器"""
    
    def __init__(self, webhook_url: str, secret: str = ""):
        self.webhook_url = webhook_url
        self.secret = secret
    
    def _sign(self) -> str:
        """生成签名"""
        if not self.secret:
            return ""
        
        timestamp = str(round(time.time() * 1000))
        secret_enc = self.secret.encode('utf-8')
        string_to_sign = f'{timestamp}\n{self.secret}'
        string_to_sign_enc = string_to_sign.encode('utf-8')
        hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
        sign = urllib.parse.quote_plus(base64.b64encode(hmac_code))
        return f"&timestamp={timestamp}&sign={sign}"
    
    def send(self, title: str, content: str, items: List[Dict] = None) -> bool:
        """发送通知"""
        try:
            # 构建消息内容
            text = f"{title}\n\n{content}\n\n"
            
            if items:
                text += "热门内容：\n"
                for idx, item in enumerate(items[:10], 1):
                    text += f"{idx}. {item.get('title', '')}\n"
                    text += f"   链接: {item.get('url', '')}\n"
                    text += f"   热度: {item.get('heat', 0)} | 平台: {item.get('platform', '')}\n\n"
            
            text += f"\n更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            
            data = {
                "msgtype": "text",
                "text": {
                    "content": text
                }
            }
            
            url = self.webhook_url + self._sign()
            response = requests.post(
                url,
                json=data,
                timeout=10
            )
            
            response.raise_for_status()
            result = response.json()
            
            if result.get('errcode') == 0:
                return True
            else:
                print(f"钉钉推送失败: {result.get('errmsg')}")
                return False
        
        except Exception as e:
            print(f"钉钉推送错误: {e}")
            return False

