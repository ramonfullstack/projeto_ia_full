# aios-api

Backend principal do **AI Enterprise Hub**: FastAPI, arquitetura hexagonal, multi-tenant, orquestração de agentes, RAG, MCP e observabilidade.

## Setup rápido

```bash
cd apps/api
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp ../../.env.example ../../.env  # ajuste variáveis
make -C ../.. up               # infra Docker na raiz do monorepo
alembic upgrade head           # quando migrations existirem
uvicorn aios_api.main:app --reload --host 0.0.0.0 --port 8000
```

Documentação completa em `/docs` na raiz do repositório.
