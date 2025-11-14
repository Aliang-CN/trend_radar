"""
邮件通知
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict
from datetime import datetime


class EmailNotifier:
    """邮件通知器"""
    
    def __init__(self, smtp_server: str, smtp_port: int, 
                 sender_email: str, sender_password: str, 
                 receiver_emails: List[str]):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.receiver_emails = receiver_emails
    
    def send(self, title: str, content: str, items: List[Dict] = None) -> bool:
        """发送通知"""
        try:
            # 构建HTML邮件内容
            html_content = f"""
            <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; }}
                    h1 {{ color: #333; }}
                    .item {{ margin: 10px 0; padding: 10px; background-color: #f5f5f5; }}
                    .item-title {{ font-weight: bold; color: #0066cc; }}
                    .item-meta {{ color: #666; font-size: 12px; }}
                </style>
            </head>
            <body>
                <h1>{title}</h1>
                <p>{content}</p>
            """
            
            if items:
                html_content += "<h2>热门内容：</h2>"
                for idx, item in enumerate(items[:20], 1):  # 邮件可以显示更多
                    html_content += f"""
                    <div class="item">
                        <div class="item-title">{idx}. <a href="{item.get('url', '')}">{item.get('title', '')}</a></div>
                        <div class="item-meta">
                            热度: {item.get('heat', 0)} | 平台: {item.get('platform', '')} | 
                            排名: {item.get('rank', 0)} | 得分: {item.get('total_score', 0):.2f}
                        </div>
                    </div>
                    """
            
            html_content += f"""
                <p style="color: #999; font-size: 12px;">
                    更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
                </p>
            </body>
            </html>
            """
            
            # 创建邮件
            msg = MIMEMultipart('alternative')
            msg['Subject'] = f"AI短剧舆情监控 - {title}"
            msg['From'] = self.sender_email
            msg['To'] = ', '.join(self.receiver_emails)
            
            msg.attach(MIMEText(html_content, 'html', 'utf-8'))
            
            # 发送邮件
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.sender_email, self.sender_password)
            server.send_message(msg)
            server.quit()
            
            return True
        
        except Exception as e:
            print(f"邮件推送错误: {e}")
            return False

