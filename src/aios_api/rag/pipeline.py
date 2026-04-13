from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel, Field


class IngestDocument(BaseModel):
    workspace_id: str
    source_uri: str
    mime_type: str
    raw_bytes: bytes | None = None


class ChunkConfig(BaseModel):
    max_tokens: int = 512
    overlap: int = 64
    strategy: str = "recursive"  # fixed | semantic | recursive


class RetrievalRequest(BaseModel):
    workspace_id: str
    query: str
    top_k: int = 8
    metadata_filter: dict[str, Any] = Field(default_factory=dict)
    use_hybrid: bool = True
    rerank: bool = True


class GroundedSpan(BaseModel):
    text: str
    source_id: str
    score: float


class RetrievalResponse(BaseModel):
    spans: list[GroundedSpan] = Field(default_factory=list)
    rewritten_query: str | None = None


@runtime_checkable
class EmbeddingPort(Protocol):
    async def embed_texts(self, texts: list[str]) -> list[list[float]]: ...


class RAGPipeline:
    """Fachada do pipeline; implementações concretas injetam VectorStore + Embedding + parsers."""

    def __init__(
        self,
        embedder: EmbeddingPort,
        vector: Any,  # VectorStorePort — Any evita import circular na base
    ) -> None:
        self._embedder = embedder
        self._vector = vector

    async def retrieve(self, request: RetrievalRequest) -> RetrievalResponse:
        raise NotImplementedError("Conectar Qdrant/pgvector + reranker na fase 2.")
