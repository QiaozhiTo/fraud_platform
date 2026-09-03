# Real-Time Fraud Detection Platform

End-to-end streaming fraud detection: Kafka ingestion → real-time feature
aggregation (Redis) → low-latency LightGBM scoring (FastAPI) → LLM-powered
alert triage (RAG).

> Built as a 4-weekend project. Progress tracked in docs/.

## Architecture (target state)

```
transaction stream (synthetic generator)
        │
        ▼
   Kafka: transactions ──► consumer: sliding-window feature aggregation ──► Redis
        │                                                                    │
        ▼                                                                    ▼
   FastAPI /score  ◄──────────────── real-time features ────────────────────┘
        │
        ▼  (high-risk)
   Kafka: fraud-alerts ──► LLM triage agent (RAG over case history) ──► investigation briefs
```

## Quickstart

```bash
docker compose up -d          # Kafka + Redis
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python src/training/train.py  # requires data/train_transaction.csv, see data/README.md
uvicorn src.serving.app:app --reload
```

## Roadmap

- [x] Phase 0: local infra (Docker Compose: Kafka KRaft, Redis)
- [ ] Phase 1: offline LightGBM baseline + FastAPI scoring service   ← weekend 1
- [ ] Phase 2: Kafka producer (synthetic transactions) + consumer     ← weekend 2
- [ ] Phase 3: real-time sliding-window features in Redis, end-to-end wiring ← weekend 3
- [ ] Phase 4: LLM triage layer (RAG + eval harness), load testing    ← weekend 4
# CS6601
