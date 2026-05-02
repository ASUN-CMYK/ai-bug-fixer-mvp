import requests
from .config import Config
import logging

logger = logging.getLogger("feishu")

def send_notification(task_id, status, summary=""):
    if not Config.FEISHU_WEBHOOK:
        logger.info(f"飞书通知模拟: 任务 {task_id} 状态 {status}, {summary}")
        return
    payload = {
        "msg_type": "text",
        "content": {"text": f"Bug修复任务 {task_id}\n状态: {status}\n{summary}"}
    }
    try:
        requests.post(Config.FEISHU_WEBHOOK, json=payload)
    except Exception as e:
        logger.error(f"通知发送失败: {e}")
