"""
Zep客户端工厂

统一兼容：
1. Zep Cloud（默认）
2. Zep Local / Legacy Community Edition
"""

from typing import Optional

from zep_cloud.client import Zep

from ..config import Config


def create_zep_client(api_key: Optional[str] = None) -> Zep:
    """创建兼容 Cloud / Local 的Zep客户端。"""
    resolved_api_key = api_key or Config.ZEP_API_KEY
    if not resolved_api_key:
        raise ValueError("ZEP_API_KEY/ZEP_API_SECRET 未配置")

    return Zep(
        api_key=resolved_api_key,
        base_url=Config.get_zep_base_url(),
    )
