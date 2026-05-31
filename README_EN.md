# EMR Archival Quality Engine

EMR Archival Quality Engine — scan quality assessment (blurriness/missing pages/unauthorized detection) + HMAC-SHA256 hash chain anchoring + integrity reporting + CLI/API dual entry points.

## Target Roles

- **IT Department**: archival configuration / batch verification
- **Medical Records Room**: pre-archival spot checks
- **Medical Affairs / Quality Control Office**: grade review evidence / DRG appeals

## Core Modules

- **M1**: Scan Quality Assessment Engine (blur detection, missing page detection, unauthorized identification)
- **M2**: Hash Chain Trust Anchoring Engine (HMAC-SHA256 + TSA timestamp)
- **M3**: Integrity Rule Engine and Report Generation
- **M4**: CLI + REST API Dual Entry Points
- **M5**: Configuration Layer and Security Stub

## Minimum Data Contract

**Input**:
- Scanned image folder
- Electronic order metadata JSON
- Quality control rules JSON

**Output**:
- Missing page list
- Blurry page list
- Hash anchoring report
- Integrity summary (JSON + HTML)

## Output Loop

Pre-archival quality control → Hash anchoring → Regulatory evidence (grade review/DRG appeals) → Audit trail (JSONL)

## Tech Stack

- Python 3.11+
- FastAPI + uvicorn
- Pillow + OpenCV
- Cryptography: cryptography (HMAC-SHA256)
- Storage: SQLite + JSONL

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# CLI usage
python -m src.cli.commands inspect ./data/sample_scan --output ./output
python -m src.cli.commands anchor ./data/sample_scan --output ./output
python -m src.cli.commands check ./data/sample_scan --output ./output
python -m src.cli.commands report ./data/sample_scan --output ./output

# API server
python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

- `POST /anchor` — perform hash anchoring
- `GET /anchors` — query anchoring history
- `GET /anchors/verify` — verify chain integrity
- `GET /docs` — OpenAPI documentation

## Deployment

Docker deployment supported:

```bash
docker build -t emr-archival-quality-engine .
docker run -p 8000:8000 emr-archival-quality-engine
```

## Configuration

Refer to `.env.example` and `config.yaml` for configuration.

---

## Support the Author

If you find this project helpful, feel free to buy me a coffee! ☕

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| Chain | Address |
|-------|---------|
| BTC | `bc1qc0f5tv577z7yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
