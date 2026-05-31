"""Tests for configuration loader."""
from __future__ import annotations

import os
from pathlib import Path

import pytest

# Ensure project root is on path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.config import (
    AppConfig,
    ServerConfig,
    StorageConfig,
    TSAConfig,
    ImageQualityConfig,
    HashChainConfig,
    LoggingConfig,
    AuditConfig,
    load_config,
    load_yaml,
    _apply_env_overrides,
    reload_config,
    get_config,
)


class TestConfigDataclasses:
    def test_server_config_defaults(self):
        cfg = ServerConfig()
        assert cfg.port == 8000
        assert cfg.host == "0.0.0.0"

    def test_tsa_config_defaults(self):
        cfg = TSAConfig()
        assert cfg.url == "http://localhost:8080/tsa"
        assert cfg.timeout == 10
        assert cfg.user == ""
        assert cfg.password == ""

    def test_image_quality_config_defaults(self):
        cfg = ImageQualityConfig()
        assert cfg.blur_threshold == 100.0
        assert cfg.page_missing_threshold == 0.05

    def test_hash_chain_config_defaults(self):
        cfg = HashChainConfig()
        assert cfg.algorithm == "HMAC-SHA256"
        assert cfg.verify_interval == 3600


class TestEnvOverrides:
    def test_apply_env_overrides_tsa(self):
        cfg: dict = {}
        os.environ["EMR_TSA_URL"] = "http://custom:9090/tsa"
        os.environ["EMR_TSA_USER"] = "custom_user"
        os.environ["EMR_TSA_PASSWORD"] = "custom_pass"
        result = _apply_env_overrides(cfg)
        assert result["tsa"]["url"] == "http://custom:9090/tsa"
        assert result["tsa"]["user"] == "custom_user"
        assert result["tsa"]["password"] == "custom_pass"
        del os.environ["EMR_TSA_URL"]
        del os.environ["EMR_TSA_USER"]
        del os.environ["EMR_TSA_PASSWORD"]

    def test_apply_env_overrides_blur_threshold(self):
        cfg: dict = {}
        os.environ["EMR_BLUR_THRESHOLD"] = "50.5"
        result = _apply_env_overrides(cfg)
        assert result["image_quality"]["blur_threshold"] == 50.5
        del os.environ["EMR_BLUR_THRESHOLD"]

    def test_apply_env_overrides_server_port(self):
        cfg: dict = {}
        os.environ["EMR_SERVER_PORT"] = "9000"
        result = _apply_env_overrides(cfg)
        assert result["server"]["port"] == 9000
        del os.environ["EMR_SERVER_PORT"]

    def test_apply_env_overrides_hash_algo(self):
        cfg: dict = {}
        os.environ["EMR_HASH_ALGO"] = "HMAC-SHA512"
        result = _apply_env_overrides(cfg)
        assert result["hash_chain"]["algorithm"] == "HMAC-SHA512"
        del os.environ["EMR_HASH_ALGO"]


class TestLoadYaml:
    def test_load_yaml_returns_dict(self):
        result = load_yaml()
        assert isinstance(result, dict)

    def test_load_yaml_sections(self):
        result = load_yaml()
        assert "server" in result
        assert "tsa" in result
        assert "image_quality" in result
        assert "hash_chain" in result


class TestLoadConfig:
    def test_load_config_returns_app_config(self):
        cfg = load_config()
        assert isinstance(cfg, AppConfig)

    def test_config_server_values(self):
        cfg = load_config()
        assert cfg.server.port == 8000
        assert cfg.server.host == "0.0.0.0"

    def test_config_tsa_values(self):
        cfg = load_config()
        assert cfg.tsa.url == "http://localhost:8080/tsa"
        assert cfg.tsa.timeout == 10

    def test_config_image_quality_values(self):
        cfg = load_config()
        assert cfg.image_quality.blur_threshold == 100.0
        assert cfg.image_quality.page_missing_threshold == 0.05

    def test_config_hash_chain_values(self):
        cfg = load_config()
        assert cfg.hash_chain.algorithm == "HMAC-SHA256"
        assert cfg.hash_chain.verify_interval == 3600

    def test_config_logging_defaults(self):
        cfg = load_config()
        assert cfg.logging.level == "INFO"


class TestGetConfigReload:
    def test_get_config_returns_singleton(self):
        cfg1 = get_config()
        cfg2 = get_config()
        assert cfg1 is cfg2

    def test_reload_config_returns_new_instance(self):
        cfg1 = get_config()
        cfg2 = reload_config()
        assert cfg1 is not cfg2
        assert isinstance(cfg2, AppConfig)