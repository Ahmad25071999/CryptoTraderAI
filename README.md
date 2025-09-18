
# CryptoTraderAI

A modular crypto trading research stack that combines:
- **LSTM-based forecasting** (optional / pluggable)
- **Signal ingestion** from external GitHub repos (read-only)
- **Rule-based strategy** and **risk management**
- **Broker adapters** (Alpaca Crypto; extendable)
- **Backtesting** and **live paper** trading modes

> ⚠️ Educational use only. This is **not** financial advice. Trade at your own risk.

---

## Quickstart

```bash
# 1) Create and activate a virtualenv (Python 3.10+ recommended)
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Copy and edit your env
cp .env.example .env

# 4) Dry-run backtest on sample data
python -m src.main --mode backtest --asset BTC-USD --start 2024-01-01 --end 2024-06-01

# 5) (Optional) Paper trade via Alpaca Crypto after setting API keys in .env
python -m src.main --mode paper --asset BTC-USD
```

## Project layout

```
CryptoTraderAI/
├─ src/
│  ├─ config/           # config loader, settings
│  ├─ data/             # data I/O and caching
│  ├─ models/           # ML models (LSTM, etc.)
│  ├─ signals/          # rule engines + external signal ingestion
│  ├─ trading/          # broker/exchange adapters + execution
│  ├─ backtest/         # backtester + metrics
│  ├─ utils/            # shared helpers
│  └─ main.py           # CLI entry
├─ tests/               # unit tests (CI will run basic ones)
├─ notebooks/           # experiments
├─ scripts/             # handy scripts
├─ requirements.txt
├─ pyproject.toml
├─ .env.example
├─ .gitignore
├─ .gitattributes
├─ LICENSE
└─ .github/workflows/ci.yml
```

## Configuration

- `.env` holds sensitive keys (never commit it).
- `config/config.yaml` holds strategy parameters.
- Command-line args override config when provided.

## GitHub Actions (CI)

- Lints, runs unit tests, builds docs (if present).
- Skips heavy ML tests by default.
- See `.github/workflows/ci.yml` for details.

## Releasing

```bash
# Tag and push
git tag -a v0.1.0 -m "first cut"
git push --tags
```

## Legal

MIT License. No warranty. You are responsible for any financial losses.
