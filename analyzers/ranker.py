"""
排序算法 - 基于权重计算综合得分
"""

from typing import List, Dict
import numpy as np


class Ranker:
    """内容排序器"""
    
    def __init__(self, weights: Dict[str, float] = None):
        """
        初始化排序器
        
        Args:
            weights: 权重配置 {'rank': 0.6, 'frequency': 0.3, 'heat': 0.1}
        """
        self.weights = weights or {
            'rank': 0.6,
            'frequency': 0.3,
            'heat': 0.1,
        }
    
    def normalize_score(self, values: List[float]) -> List[float]:
        """归一化分数（0-1范围）"""
        if not values:
            return []
        
        values = np.array(values)
        min_val = values.min()
        max_val = values.max()
        
        if max_val == min_val:
            return [1.0] * len(values)
        
        normalized = (values - min_val) / (max_val - min_val)
        return normalized.tolist()
    
    def calculate_rank_score(self, rank: int, max_rank: int) -> float:
        """计算排名得分（排名越靠前得分越高）"""
        if max_rank == 0:
            return 0.0
        return 1.0 - (rank - 1) / max_rank
    
    def calculate_frequency_score(self, keyword_score: int, max_keyword_score: int) -> float:
        """计算关键词频次得分"""
        if max_keyword_score == 0:
            return 0.0
        return keyword_score / max_keyword_score
    
    def calculate_heat_score(self, heat: float, max_heat: float) -> float:
        """计算热度得分"""
        if max_heat == 0:
            return 0.0
        # 使用对数缩放，避免热度值过大影响
        import math
        if heat <= 0:
            return 0.0
        return math.log(heat + 1) / math.log(max_heat + 1)
    
    def rank(self, items: List[Dict]) -> List[Dict]:
        """对内容进行排序"""
        if not items:
            return []
        
        # 获取最大值用于归一化
        ranks = [item.get('rank', 0) for item in items]
        keyword_scores = [item.get('keyword_score', 0) for item in items]
        heats = [item.get('heat', 0) for item in items]
        
        max_rank = max(ranks) if ranks else 1
        max_keyword_score = max(keyword_scores) if keyword_scores else 1
        max_heat = max(heats) if heats else 1
        
        # 计算综合得分
        for item in items:
            rank = item.get('rank', 0)
            keyword_score = item.get('keyword_score', 0)
            heat = item.get('heat', 0)
            
            # 计算各项得分
            rank_score = self.calculate_rank_score(rank, max_rank)
            frequency_score = self.calculate_frequency_score(keyword_score, max_keyword_score)
            heat_score = self.calculate_heat_score(heat, max_heat)
            
            # 加权综合得分
            total_score = (
                rank_score * self.weights['rank'] +
                frequency_score * self.weights['frequency'] +
                heat_score * self.weights['heat']
            )
            
            item['rank_score'] = rank_score
            item['frequency_score'] = frequency_score
            item['heat_score'] = heat_score
            item['total_score'] = total_score
        
        # 按综合得分排序
        sorted_items = sorted(items, key=lambda x: x.get('total_score', 0), reverse=True)
        
        return sorted_items

