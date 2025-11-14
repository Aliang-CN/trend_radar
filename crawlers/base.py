"""
基础爬虫类
"""

import time
import requests
from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from datetime import datetime
from fake_useragent import UserAgent


class BaseCrawler(ABC):
    """爬虫基类"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.ua = UserAgent() if config.get('use_fake_useragent', True) else None
        self.request_interval = config.get('request_interval', 2)
        self.request_timeout = config.get('request_timeout', 30)
        self.retry_times = config.get('retry_times', 3)
    
    def get_headers(self) -> Dict[str, str]:
        """获取请求头"""
        headers = {
            'User-Agent': self.ua.random if self.ua else 'Mozilla/5.0',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        }
        return headers
    
    def request(self, url: str, method: str = 'GET', **kwargs) -> Optional[requests.Response]:
        """发送HTTP请求（带重试）"""
        headers = kwargs.pop('headers', {})
        headers.update(self.get_headers())
        
        for attempt in range(self.retry_times):
            try:
                response = requests.request(
                    method=method,
                    url=url,
                    headers=headers,
                    timeout=self.request_timeout,
                    **kwargs
                )
                response.raise_for_status()
                time.sleep(self.request_interval)
                return response
            except Exception as e:
                if attempt == self.retry_times - 1:
                    print(f"请求失败 {url}: {e}")
                    return None
                time.sleep(2 ** attempt)
        
        return None
    
    @abstractmethod
    def crawl_trending(self) -> List[Dict]:
        """
        爬取热门内容
        返回格式：
        [
            {
                'title': '标题',
                'content': '内容',
                'url': '链接',
                'platform': '平台名称',
                'rank': 排名,
                'heat': 热度值,
                'publish_time': '发布时间',
                'author': '作者',
            }
        ]
        """
        pass
    
    def normalize_data(self, raw_data: Dict) -> Dict:
        """标准化数据格式"""
        return {
            'title': raw_data.get('title', ''),
            'content': raw_data.get('content', ''),
            'url': raw_data.get('url', ''),
            'platform': self.__class__.__name__.replace('Crawler', '').lower(),
            'rank': raw_data.get('rank', 0),
            'heat': raw_data.get('heat', 0),
            'publish_time': raw_data.get('publish_time', datetime.now().isoformat()),
            'author': raw_data.get('author', ''),
            'crawl_time': datetime.now().isoformat(),
        }

