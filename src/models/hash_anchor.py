from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, Field


class HashAnchor(BaseModel):
    """哈希锚点模型"""

    chain_id: str = Field(..., description="链ID")
    prev_hash: Optional[str] = Field(None, description="前驱哈希值")
    curr_hash: str = Field(..., description="当前哈希值")
    tsa_timestamp: Optional[datetime] = Field(None, description="TSA时间戳")
    signer_id: str = Field(..., description="签名者ID")
    status: Literal["pending", "anchored", "verified", "expired"] = Field(
        default="pending", description="状态"
    )
    tsa_cert_id: Optional[str] = Field(None, description="TSA证书ID")
    signature: Optional[str] = Field(None, description="签名值")
    doc_id: Optional[str] = Field(None, description="关联文档ID")

    class Config:
        json_schema_extra = {
            "example": {
                "chain_id": "chain_2025_001",
                "prev_hash": "0000previoushash...",
                "curr_hash": "abcd1234hash...",
                "tsa_timestamp": "2025-01-15T10:35:00",
                "signer_id": "D001",
                "status": "anchored",
                "tsa_cert_id": "TSA_CERT_001",
                "signature": "signature_value...",
                "doc_id": "<EXAMPLE_DOC_ID>"
            }
        }