import pytest
from datetime import datetime
from pydantic import ValidationError

from src.models import (
    ScanDocument,
    HashAnchor,
    CompletenessResult,
    AuditLogEntry,
)
from src.models.completeness_result import MissingPage, BlurryPage, UnauthorizedFlag


class TestScanDocument:
    """ScanDocument 模型测试"""

    def test_valid_scan_document(self):
        doc = ScanDocument(
            patient_id="P001",
            doc_id="D001",
            scan_path="/data/scans/test.pdf",
            scan_timestamp=datetime(2025, 1, 15, 10, 30, 0),
            page_count=5,
            file_hash="abc123hash",
        )
        assert doc.patient_id == "P001"
        assert doc.doc_id == "D001"
        assert doc.page_count == 5

    def test_scan_document_with_optional_fields(self):
        doc = ScanDocument(
            patient_id="P001",
            doc_id="D001",
            scan_path="/data/scans/test.pdf",
            scan_timestamp=datetime(2025, 1, 15, 10, 30, 0),
            page_count=5,
            signatures=[{"signer_id": "S001", "signer_name": "张三"}],
            scan_operator="李四",
            department="病案室",
            doc_type="出院小结",
        )
        assert len(doc.signatures) == 1
        assert doc.scan_operator == "李四"

    def test_scan_document_missing_required_field(self):
        with pytest.raises(ValidationError):
            ScanDocument(
                patient_id="P001",
                # missing doc_id
                scan_path="/data/scans/test.pdf",
                scan_timestamp=datetime(2025, 1, 15, 10, 30, 0),
                page_count=5,
            )


class TestHashAnchor:
    """HashAnchor 模型测试"""

    def test_valid_hash_anchor(self):
        anchor = HashAnchor(
            chain_id="chain_001",
            prev_hash="prevhash123",
            curr_hash="currhash456",
            signer_id="D001",
        )
        assert anchor.chain_id == "chain_001"
        assert anchor.status == "pending"

    def test_hash_anchor_with_tsa(self):
        anchor = HashAnchor(
            chain_id="chain_001",
            prev_hash="prevhash123",
            curr_hash="currhash456",
            tsa_timestamp=datetime(2025, 1, 15, 10, 35, 0),
            signer_id="D001",
            status="anchored",
        )
        assert anchor.status == "anchored"
        assert anchor.tsa_timestamp == datetime(2025, 1, 15, 10, 35, 0)

    def test_hash_anchor_invalid_status(self):
        with pytest.raises(ValidationError):
            HashAnchor(
                chain_id="chain_001",
                curr_hash="currhash456",
                signer_id="D001",
                status="invalid_status",
            )


class TestMissingPage:
    """MissingPage 模型测试"""

    def test_valid_missing_page(self):
        page = MissingPage(page_index=2, expected_doc_type="手术知情同意书")
        assert page.page_index == 2
        assert page.expected_doc_type == "手术知情同意书"


class TestBlurryPage:
    """BlurryPage 模型测试"""

    def test_valid_blurry_page(self):
        page = BlurryPage(page_index=4, blur_score=45.2, threshold=100.0)
        assert page.blur_score == 45.2


class TestUnauthorizedFlag:
    """UnauthorizedFlag 模型测试"""

    def test_valid_unauthorized_flag(self):
        flag = UnauthorizedFlag(
            page_index=3,
            reason="missing_signature",
            missing_metadata=["signer_id", "timestamp"],
        )
        assert len(flag.missing_metadata) == 2


class TestCompletenessResult:
    """CompletenessResult 模型测试"""

    def test_valid_completeness_result(self):
        result = CompletenessResult(
            scan_id="scan_001",
            missing_pages=[
                MissingPage(page_index=2, expected_doc_type="手术知情同意书")
            ],
            blurry_pages=[BlurryPage(page_index=4, blur_score=45.2, threshold=100.0)],
            unauthorized_flags=[],
            completeness_score=85.0,
        )
        assert result.completeness_score == 85.0
        assert len(result.missing_pages) == 1
        assert len(result.blurry_pages) == 1

    def test_completeness_result_defaults(self):
        result = CompletenessResult(scan_id="scan_001")
        assert result.completeness_score == 100.0
        assert result.missing_pages == []
        assert result.blurry_pages == []
        assert result.unauthorized_flags == []


class TestAuditLogEntry:
    """AuditLogEntry 模型测试"""

    def test_valid_audit_log_entry(self):
        entry = AuditLogEntry(
            action="SCAN_INSPECT",
            user_id="operator_001",
            result="success",
            details={"scan_id": "scan_001"},
        )
        assert entry.action == "SCAN_INSPECT"
        assert entry.result == "success"

    def test_audit_log_entry_with_optional_fields(self):
        entry = AuditLogEntry(
            action="SCAN_INSPECT",
            user_id="operator_001",
            result="failure",
            details={"scan_id": "scan_001"},
            ip_address="192.168.1.100",
            error_message="File not found",
        )
        assert entry.error_message == "File not found"

    def test_audit_log_entry_invalid_result(self):
        with pytest.raises(ValidationError):
            AuditLogEntry(
                action="SCAN_INSPECT",
                user_id="operator_001",
                result="invalid_result",
            )