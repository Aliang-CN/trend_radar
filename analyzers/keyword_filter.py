"""
关键词筛选器
"""

import re
from typing import List, Dict, Set
from pathlib import Path


class KeywordFilter:
    """关键词筛选器"""
    
    def __init__(self, keywords_file: str = "config/ai_drama_keywords.txt"):
        self.keywords_file = keywords_file
        self.normal_keywords: List[str] = []
        self.required_keywords: List[str] = []
        self.excluded_keywords: List[str] = []
        self.load_keywords()
    
    def load_keywords(self):
        """加载关键词"""
        try:
            keywords_path = Path(self.keywords_file)
            if not keywords_path.exists():
                print(f"关键词文件不存在: {self.keywords_file}")
                return
            
            with open(keywords_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    # 跳过空行和注释
                    if not line or line.startswith('#'):
                        continue
                    
                    # 必须关键词（+前缀）
                    if line.startswith('+'):
                        keyword = line[1:].strip()
                        if keyword:
                            self.required_keywords.append(keyword)
                    # 过滤关键词（!前缀）
                    elif line.startswith('!'):
                        keyword = line[1:].strip()
                        if keyword:
                            self.excluded_keywords.append(keyword)
                    # 普通关键词
                    else:
                        self.normal_keywords.append(line)
        
        except Exception as e:
            print(f"加载关键词失败: {e}")
    
    def match_keyword(self, text: str, keyword: str) -> bool:
        """匹配关键词（不区分大小写）"""
        return keyword.lower() in text.lower()
    
    def filter(self, items: List[Dict]) -> List[Dict]:
        """筛选符合关键词的内容"""
        filtered_items = []
        
        if not items:
            return filtered_items
        
        for item in items:
            # 合并标题和内容
            title = str(item.get('title', '') or '')
            content = str(item.get('content', '') or '')
            text = f"{title} {content}"
            
            # 检查排除关键词
            excluded = False
            for exclude_keyword in self.excluded_keywords:
                if self.match_keyword(text, exclude_keyword):
                    excluded = True
                    break
            
            if excluded:
                continue
            
            # 检查必须关键词
            required_match = True
            if self.required_keywords:
                required_match = False
                for required_keyword in self.required_keywords:
                    if self.match_keyword(text, required_keyword):
                        required_match = True
                        break
                
                if not required_match:
                    continue
            
            # 检查普通关键词
            keyword_match = False
            matched_keywords = []
            for keyword in self.normal_keywords:
                if self.match_keyword(text, keyword):
                    keyword_match = True
                    matched_keywords.append(keyword)
            
            # 如果没有普通关键词，只要有必须关键词匹配即可
            if not self.normal_keywords or keyword_match:
                item['matched_keywords'] = matched_keywords
                item['keyword_score'] = len(matched_keywords)
                filtered_items.append(item)
        
        return filtered_items
    
    def calculate_keyword_frequency(self, items: List[Dict]) -> Dict[str, int]:
        """计算关键词出现频次"""
        frequency = {}
        
        for item in items:
            text = f"{item.get('title', '')} {item.get('content', '')}"
            for keyword in self.normal_keywords + self.required_keywords:
                if self.match_keyword(text, keyword):
                    frequency[keyword] = frequency.get(keyword, 0) + 1
        
        return frequency

