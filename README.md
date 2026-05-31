# 电子病案归档完整性质量引擎

电子病案归档完整性质量引擎 — 翻拍质量评估（模糊/缺页/非授权）+ HMAC-SHA256 哈希链锚定 + 完整性报告 + CLI/API 双入口。

## 目标岗位

- **信息科**：归档配置/批量核查
- **病案室**：归档前抽检
- **医务部/质控办**：等级评审举证/DRG申诉

## 核心模块

- **M1**：翻拍质量评估引擎（模糊度检测、缺页检测、非授权识别）
- **M2**：哈希链可信锚定引擎（HMAC-SHA256 + TSA 时间戳）
- **M3**：完整性规则引擎与报告生成
- **M4**：CLI + REST API 双入口
- **M5**：配置层与安全 stub

## 最小数据契约

**输入**：
- 翻拍图像文件夹
- 电子医嘱元数据 JSON
- 质控规则 JSON

**输出**：
- 缺页清单
- 模糊页清单
- 哈希锚定报告
- 完整性汇总（JSON + HTML）

## 输出闭环

归档前质控 → 哈希锚定 → 监管举证（等级评审/DRG申诉）→ 审计留痕（JSONL）

## 技术栈

- Python 3.11+
- FastAPI + uvicorn
- Pillow + OpenCV
- 加密：cryptography (HMAC-SHA256)
- 存储：SQLite + JSONL

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# CLI 用法
python -m src.cli.commands inspect ./data/sample_scan --output ./output
python -m src.cli.commands anchor ./data/sample_scan --output ./output
python -m src.cli.commands check ./data/sample_scan --output ./output
python -m src.cli.commands report ./data/sample_scan --output ./output

# API 服务
python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000
```

## API 端点

- `POST /anchor` — 执行哈希锚定
- `GET /anchors` — 查询锚定历史
- `GET /anchors/verify` — 验证链完整性
- `GET /docs` — OpenAPI 文档

## 部署

支持 Docker 部署：

```bash
docker build -t emr-archival-quality-engine .
docker run -p 8000:8000 emr-archival-quality-engine
```

## 配置

参考 `.env.example` 和 `config.yaml` 进行配置。

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！
Wechat:gdgdmp
![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |