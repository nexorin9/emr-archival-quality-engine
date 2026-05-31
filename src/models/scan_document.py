from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class ScanDocument(BaseModel):
    """翻拍文档元数据模型"""

    patient_id: str = Field(..., description="患者ID")
    doc_id: str = Field(..., description="文档ID")
    scan_path: str = Field(..., description="翻拍件路径")
    scan_timestamp: datetime = Field(..., description="翻拍时间")
    page_count: int = Field(..., description="页数")
    file_hash: Optional[str] = Field(None, description="文件SHA256哈希")
    signatures: Optional[List[dict]] = Field(default_factory=list, description="签名列表")
    scan_operator: Optional[str] = Field(None, description="翻拍操作员")
    department: Optional[str] = Field(None, description="科室")
    doc_type: Optional[str] = Field(None, description="文档类型")

    class Config:
        json_schema_extra = {
            "example": {
                "patient_id": "<EXAMPLE_PATIENT_ID>",
                "doc_id": "<EXAMPLE_DOC_ID>",
                "scan_path": "/data/scans/2025/example.pdf",
                "scan_timestamp": "2025-01-15T10:30:00",
                "page_count": 5,
                "file_hash": "a]b3c4d5e6f789...",
                "signatures": [
                    {"signer_id": "D001", "signer_name": "张三", "timestamp": "2025-01-15T10:25:00"}
                ],
                "scan_operator": "李四",
                "department": "病案室",
                "doc_type": "出院小结"
            }
        }