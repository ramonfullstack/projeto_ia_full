from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "aios_http_requests_total",
    "Total de requisições HTTP",
    labelnames=("method", "path", "status"),
)

REQUEST_LATENCY = Histogram(
    "aios_http_request_duration_seconds",
    "Latência de requisições HTTP",
    labelnames=("method", "path"),
    buckets=(0.01, 0.05, 0.1, 0.25, 0.5, 1, 2, 5),
)

AGENT_RUNS = Counter(
    "aios_agent_runs_total",
    "Execuções de agente",
    labelnames=("workspace_id", "agent_role", "status"),
)

TOKEN_USAGE = Counter(
    "aios_llm_tokens_total",
    "Tokens consumidos por modelo",
    labelnames=("model", "type"),
)
