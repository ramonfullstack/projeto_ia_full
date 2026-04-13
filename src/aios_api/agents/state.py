from typing import Any, NotRequired, TypedDict


class AgentGraphState(TypedDict, total=False):
    """Estado compartilhado do workflow (compatível com reducers do LangGraph quando habilitado)."""

    tenant_id: str
    workspace_id: str
    user_id: str
    trace_id: str
    messages: list[dict[str, Any]]
    plan: NotRequired[list[str]]
    retrieval_context: NotRequired[list[dict[str, Any]]]
    tool_results: NotRequired[list[dict[str, Any]]]
    draft_answer: NotRequired[str]
    critique: NotRequired[str]
    eval_scores: NotRequired[dict[str, float]]
    phase: str
    requires_human: bool
