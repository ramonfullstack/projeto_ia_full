from pydantic import BaseModel, Field


class ToolPolicy(BaseModel):
    """Política por ferramenta/skill: RBAC + limites + ambiente de execução."""

    tool_name: str
    allowed_roles: set[str] = Field(default_factory=set)
    max_calls_per_run: int = 10
    require_approval: bool = False
    network_egress: bool = False


class AgentPolicyBundle(BaseModel):
    tools: list[ToolPolicy] = Field(default_factory=list)
    model_allowlist: list[str] = Field(default_factory=list)
