"""
B站爬虫 - 抓取AI短剧相关内容
"""

import re
import json
from typing import List, Dict
from bs4 import BeautifulSoup
from .base import BaseCrawler


class BilibiliCrawler(BaseCrawler):
    """B站热点爬虫"""
    
    def __init__(self, config: Dict):
        super().__init__(config)
        self.base_url = "https://www.bilibili.com"
        self.trending_url = "https://api.bilibili.com/x/web-interface/popular"
        self.search_url = "https://api.bilibili.com/x/web-interface/search/type"
    
    def crawl_trending(self) -> List[Dict]:
        """爬取B站热门内容"""
        results = []
        
        try:
            response = self.request(self.trending_url)
            
            if response:
                data = response.json()
                videos = data.get('data', {}).get('list', [])
                
                for idx, video in enumerate(videos, 1):
                    result = {
                        'title': video.get('title', ''),
                        'content': video.get('description', ''),
                        'url': f"{self.base_url}/video/{video.get('bvid', '')}",
                        'rank': idx,
                        'heat': video.get('stat', {}).get('view', 0),
                        'publish_time': video.get('pubdate', ''),
                        'author': video.get('owner', {}).get('name', ''),
                    }
                    results.append(self.normalize_data(result))
        
        except Exception as e:
            print(f"B站爬虫错误: {e}")
        
        return results
    
    def search_ai_drama(self, keyword: str = "AI短剧") -> List[Dict]:
        """搜索AI短剧相关内容"""
        results = []
        
        try:
            params = {
                'search_type': 'video',
                'keyword': keyword,
                'page': 1,
                'pagesize': 50,
            }
            response = self.request(self.search_url, params=params)
            
            if response:
                data = response.json()
                videos = data.get('data', {}).get('result', [])
                
                for idx, video in enumerate(videos, 1):
                    result = {
                        'title': video.get('title', ''),
                        'content': video.get('description', ''),
                        'url': f"{self.base_url}/video/{video.get('bvid', '')}",
                        'rank': idx,
                        'heat': video.get('play', 0),
                        'publish_time': video.get('pubdate', ''),
                        'author': video.get('author', ''),
                    }
                    results.append(self.normalize_data(result))
        
        except Exception as e:
            print(f"B站搜索错误: {e}")
        
        return results

