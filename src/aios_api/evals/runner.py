from pydantic import BaseModel, Field


class EvalExample(BaseModel):
    id: str
    input_text: str
    expected: str | None = None
    metadata: dict[str, str] = Field(default_factory=dict)


class EvalRunResult(BaseModel):
    example_id: str
    scores: dict[str, float] = Field(default_factory=dict)
    latency_ms: float = 0.0
    cost_usd: float = 0.0


class EvalRunner:
    """Orquestra batches contra golden sets; persistência em Postgres na fase 2."""

    async def run_batch(self, examples: list[EvalExample]) -> list[EvalRunResult]:
        return [EvalRunResult(example_id=ex.id, scores={"placeholder": 0.0}) for ex in examples]
