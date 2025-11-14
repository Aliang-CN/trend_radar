"""
HTML报告生成器
"""

import json
from pathlib import Path
from typing import List, Dict
from datetime import datetime
from jinja2 import Template


class HTMLReportGenerator:
    """HTML报告生成器"""
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def generate(self, items: List[Dict], title: str = "AI短剧舆情监控报告") -> str:
        """生成HTML报告"""
        # HTML模板
        html_template = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }}</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 12px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 32px;
            margin-bottom: 10px;
        }
        
        .header .meta {
            font-size: 14px;
            opacity: 0.9;
        }
        
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }
        
        .stat-card {
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.05);
            text-align: center;
        }
        
        .stat-value {
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 5px;
        }
        
        .stat-label {
            font-size: 14px;
            color: #666;
        }
        
        .content {
            padding: 30px;
        }
        
        .item {
            border-left: 4px solid #667eea;
            padding: 20px;
            margin-bottom: 20px;
            background: #f8f9fa;
            border-radius: 4px;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        
        .item:hover {
            transform: translateX(5px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        
        .item-header {
            display: flex;
            justify-content: space-between;
            align-items: start;
            margin-bottom: 10px;
        }
        
        .item-title {
            font-size: 18px;
            font-weight: bold;
            color: #333;
            flex: 1;
            margin-right: 15px;
        }
        
        .item-title a {
            color: #667eea;
            text-decoration: none;
        }
        
        .item-title a:hover {
            text-decoration: underline;
        }
        
        .item-rank {
            background: #667eea;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 14px;
            font-weight: bold;
        }
        
        .item-meta {
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
            font-size: 14px;
            color: #666;
            margin-top: 10px;
        }
        
        .meta-item {
            display: flex;
            align-items: center;
            gap: 5px;
        }
        
        .meta-item strong {
            color: #333;
        }
        
        .keywords {
            margin-top: 10px;
        }
        
        .keyword-tag {
            display: inline-block;
            background: #e3f2fd;
            color: #1976d2;
            padding: 4px 8px;
            border-radius: 4px;
            font-size: 12px;
            margin-right: 5px;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            color: #666;
            font-size: 14px;
            border-top: 1px solid #eee;
        }
        
        .empty {
            text-align: center;
            padding: 60px 20px;
            color: #999;
        }
        
        .empty-icon {
            font-size: 64px;
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{ title }}</h1>
            <div class="meta">生成时间: {{ generate_time }}</div>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-value">{{ total_count }}</div>
                <div class="stat-label">总内容数</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{{ platform_count }}</div>
                <div class="stat-label">平台数</div>
            </div>
            <div class="stat-card">
                <div class="stat-value">{{ total_heat }}</div>
                <div class="stat-label">总热度</div>
            </div>
        </div>
        
        <div class="content">
            {% if items %}
                {% for item in items %}
                <div class="item">
                    <div class="item-header">
                        <div class="item-title">
                            <a href="{{ item.url }}" target="_blank">{{ item.title }}</a>
                        </div>
                        <div class="item-rank">#{{ item.rank }}</div>
                    </div>
                    
                    {% if item.content %}
                    <div style="color: #666; margin: 10px 0; line-height: 1.6;">
                        {{ item.content[:200] }}{% if item.content|length > 200 %}...{% endif %}
                    </div>
                    {% endif %}
                    
                    <div class="item-meta">
                        <div class="meta-item">
                            <strong>平台:</strong> {{ item.platform }}
                        </div>
                        <div class="meta-item">
                            <strong>热度:</strong> {{ item.heat }}
                        </div>
                        <div class="meta-item">
                            <strong>得分:</strong> {{ "%.2f"|format(item.total_score) }}
                        </div>
                        {% if item.author %}
                        <div class="meta-item">
                            <strong>作者:</strong> {{ item.author }}
                        </div>
                        {% endif %}
                        {% if item.publish_time %}
                        <div class="meta-item">
                            <strong>发布时间:</strong> {{ item.publish_time[:10] }}
                        </div>
                        {% endif %}
                    </div>
                    
                    {% if item.matched_keywords %}
                    <div class="keywords">
                        {% for keyword in item.matched_keywords %}
                        <span class="keyword-tag">{{ keyword }}</span>
                        {% endfor %}
                    </div>
                    {% endif %}
                </div>
                {% endfor %}
            {% else %}
                <div class="empty">
                    <div class="empty-icon">📭</div>
                    <div>暂无数据</div>
                </div>
            {% endif %}
        </div>
        
        <div class="footer">
            AI短剧舆情监控系统 | 让算法为你服务，用AI理解热点
        </div>
    </div>
</body>
</html>
        """
        
        # 统计数据
        platforms = set(item.get('platform', '') for item in items if item.get('platform'))
        total_heat = sum(item.get('heat', 0) or 0 for item in items)
        
        # 渲染模板
        template = Template(html_template)
        html_content = template.render(
            title=title,
            generate_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            total_count=len(items),
            platform_count=len(platforms),
            total_heat=total_heat,
            items=items
        )
        
        # 保存文件
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"ai_drama_report_{timestamp}.html"
            filepath = self.output_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            # 同时保存JSON数据
            json_filename = f"ai_drama_data_{timestamp}.json"
            json_filepath = self.output_dir / json_filename
            
            with open(json_filepath, 'w', encoding='utf-8') as f:
                json.dump(items, f, ensure_ascii=False, indent=2)
            
            print(f"报告已生成: {filepath}")
            print(f"数据已保存: {json_filepath}")
            
            return str(filepath)
        except Exception as e:
            print(f"保存文件失败: {e}")
            import traceback
            traceback.print_exc()
            raise

