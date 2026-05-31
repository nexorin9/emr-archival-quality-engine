from datetime import datetime
from typing import Optional, Literal, Any
from pydantic import BaseModel, Field


class AuditLogEntry(BaseModel):
    """审计日志条目"""

    timestamp: datetime = Field(default_factory=datetime.now, description="时间戳")
    action: str = Field(..., description="操作类型")
    user_id: str = Field(..., description="用户ID")
    result: Literal["success", "failure", "warning"] = Field(
        default="success", description="结果"
    )
    details: Optional[dict] = Field(default_factory=dict, description="详情")
    ip_address: Optional[str] = Field(None, description="IP地址")
    session_id: Optional[str] = Field(None, description="会话ID")
    error_message: Optional[str] = Field(None, description="错误信息")

    class Config:
        json_schema_extra = {
            "example": {
                "timestamp": "2025-01-15T10:30:00",
                "action": "SCAN_INSPECT",
                "user_id": "operator_001",
                "result": "success",
                "details": {"scan_id": "<EXAMPLE_DOC_ID>", "blurry_pages": 1},
                "ip_address": "192.168.1.100",
                "session_id": "sess_abc123",
                "error_message": None
            }
        }