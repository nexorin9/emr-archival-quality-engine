from typing import List, Optional
from pydantic import BaseModel, Field


class BlurryPage(BaseModel):
    """模糊页面"""

    page_index: int = Field(..., description="页码（0基）")
    blur_score: float = Field(..., description="模糊度得分")
    threshold: float = Field(..., description="阈值")


class MissingPage(BaseModel):
    """缺页记录"""

    page_index: int = Field(..., description="缺失页码")
    expected_doc_type: str = Field(..., description="缺失的文档类型")


class UnauthorizedFlag(BaseModel):
    """非授权翻拍标记"""

    page_index: int = Field(..., description="页码")
    reason: str = Field(..., description="原因")
    missing_metadata: List[str] = Field(default_factory=list, description="缺失的元数据字段")


class CompletenessResult(BaseModel):
    """完整性检查结果"""

    scan_id: str = Field(..., description="翻拍件ID")
    missing_pages: List[MissingPage] = Field(default_factory=list, description="缺页列表")
    blurry_pages: List[BlurryPage] = Field(default_factory=list, description="模糊页列表")
    unauthorized_flags: List[UnauthorizedFlag] = Field(
        default_factory=list, description="非授权标记列表"
    )
    completeness_score: float = Field(
        default=100.0, description="完整性评分（0-100）"
    )
    report_path: Optional[str] = Field(None, description="报告路径")
    inspector_id: Optional[str] = Field(None, description="检查员ID")
    inspection_timestamp: Optional[str] = Field(None, description="检查时间戳")

    class Config:
        json_schema_extra = {
            "example": {
                "scan_id": "<EXAMPLE_DOC_ID>",
                "missing_pages": [
                    {"page_index": 2, "expected_doc_type": "手术知情同意书"}
                ],
                "blurry_pages": [
                    {"page_index": 4, "blur_score": 45.2, "threshold": 100.0}
                ],
                "unauthorized_flags": [],
                "completeness_score": 85.0,
                "report_path": "/data/reports/scan_001_report.json",
                "inspector_id": "inspector_001",
                "inspection_timestamp": "2025-01-15T11:00:00"
            }
        }