"""
通知模块 - 支持多种推送方式
"""

from .wechat import WeChatNotifier
from .feishu import FeishuNotifier
from .dingtalk import DingTalkNotifier
from .telegram import TelegramNotifier
from .email import EmailNotifier

__all__ = [
    'WeChatNotifier',
    'FeishuNotifier',
    'DingTalkNotifier',
    'TelegramNotifier',
    'EmailNotifier',
]

