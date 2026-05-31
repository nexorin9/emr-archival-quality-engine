"""Configuration loader for EMR Archival Quality Engine."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

# Project root is two levels above src/ (emr-archival-quality-engine/src/config.py → project root)
_PROJECT_ROOT = Path(__file__).parent.parent


@dataclass
class ServerConfig:
    port: int = 8000
    host: str = "0.0.0.0"


@dataclass
class StorageConfig:
    db_path: str = "data/emr_archival.db"


@dataclass
class TSAConfig:
    url: str = "http://localhost:8080/tsa"
    timeout: int = 10
    user: str = ""
    password: str = ""


@dataclass
class RulesConfig:
    file_path: str = "config/rules_schema.json"


@dataclass
class ReportingFormatConfig:
    json: bool = True
    html: bool = True


@dataclass
class ReportingConfig:
    format: ReportingFormatConfig = field(default_factory=ReportingFormatConfig)
    output_dir: str = "output/reports"
    template_dir: str = "src/report_generator/templates"


@dataclass
class ImageQualityConfig:
    blur_threshold: float = 100.0
    page_missing_threshold: float = 0.05
    rules_file: str = "src/image_quality_engine/rules/page_order_rules.json"


@dataclass
class HashChainConfig:
    algorithm: str = "HMAC-SHA256"
    verify_interval: int = 3600


@dataclass
class LoggingConfig:
    level: str = "INFO"
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    file: str = "logs/emr_archival.log"


@dataclass
class AuditConfig:
    jsonl_path: str = "logs/audit.jsonl"
    sqlite_path: str = "data/emr_archival.db"


@dataclass
class AppConfig:
    server: ServerConfig = field(default_factory=ServerConfig)
    storage: StorageConfig = field(default_factory=StorageConfig)
    tsa: TSAConfig = field(default_factory=TSAConfig)
    rules: RulesConfig = field(default_factory=RulesConfig)
    reporting: ReportingConfig = field(default_factory=ReportingConfig)
    image_quality: ImageQualityConfig = field(default_factory=ImageQualityConfig)
    hash_chain: HashChainConfig = field(default_factory=HashChainConfig)
    logging: LoggingConfig = field(default_factory=LoggingConfig)
    audit: AuditConfig = field(default_factory=AuditConfig)


def _apply_env_overrides(cfg: dict[str, Any], prefix: str = "EMR_") -> dict[str, Any]:
    """Apply environment variable overrides to config dict."""
    env_mappings = {
        "TSA_URL": ("tsa", "url"),
        "TSA_USER": ("tsa", "user"),
        "TSA_PASSWORD": ("tsa", "password"),
        "HASH_ALGO": ("hash_chain", "algorithm"),
        "BLUR_THRESHOLD": ("image_quality", "blur_threshold"),
        "PAGE_MISSING_THRESHOLD": ("image_quality", "page_missing_threshold"),
        "CHAIN_VERIFY_INTERVAL": ("hash_chain", "verify_interval"),
        "LOG_LEVEL": ("logging", "level"),
        "SERVER_PORT": ("server", "port"),
        "SERVER_HOST": ("server", "host"),
        "STORAGE_DB_PATH": ("storage", "db_path"),
    }
    for env_key, (section, field_name) in env_mappings.items():
        env_val = os.environ.get(prefix + env_key)
        if env_val is not None:
            if section not in cfg:
                cfg[section] = {}
            # Type coerce
            if field_name == "port":
                env_val = int(env_val)
            elif field_name in ("blur_threshold", "page_missing_threshold", "timeout", "verify_interval"):
                env_val = float(env_val)
            cfg[section][field_name] = env_val
    return cfg


def _dict_to_config(d: dict[str, Any]) -> AppConfig:
    """Convert a flat dict to AppConfig dataclass."""
    return AppConfig(
        server=ServerConfig(**d.get("server", {})),
        storage=StorageConfig(**d.get("storage", {})),
        tsa=TSAConfig(**d.get("tsa", {})),
        rules=RulesConfig(**d.get("rules", {})),
        reporting=ReportingConfig(
            format=ReportingFormatConfig(**d.get("reporting", {}).get("format", {})),
            output_dir=d.get("reporting", {}).get("output_dir", "output/reports"),
            template_dir=d.get("reporting", {}).get("template_dir", "src/report_generator/templates"),
        ),
        image_quality=ImageQualityConfig(**d.get("image_quality", {})),
        hash_chain=HashChainConfig(**d.get("hash_chain", {})),
        logging=LoggingConfig(**d.get("logging", {})),
        audit=AuditConfig(**d.get("audit", {})),
    )


def load_yaml(config_path: Path | None = None) -> dict[str, Any]:
    """Load configuration from YAML file."""
    if config_path is None:
        config_path = _PROJECT_ROOT / "config.yaml"
    if not config_path.exists():
        return {}
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def load_env() -> dict[str, Any]:
    """Load configuration from environment variables only."""
    cfg: dict[str, Any] = {}
    return _apply_env_overrides(cfg)


def load_config(config_path: Path | None = None) -> AppConfig:
    """
    Load configuration with precedence:
    1. config.yaml defaults
    2. Environment variables override (EMR_ prefixed)
    """
    yaml_cfg = load_yaml(config_path)
    # Apply env overrides on top of yaml
    merged = _apply_env_overrides(yaml_cfg)
    return _dict_to_config(merged)


# Module-level singleton
_config: AppConfig | None = None


def get_config() -> AppConfig:
    """Get the global config singleton, loading on first call."""
    global _config
    if _config is None:
        _config = load_config()
    return _config


def reload_config(config_path: Path | None = None) -> AppConfig:
    """Force reload configuration from disk and environment."""
    global _config
    _config = load_config(config_path)
    return _config