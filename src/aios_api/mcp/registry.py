from pydantic import BaseModel, Field, HttpUrl


class MCPServerRecord(BaseModel):
    id: str
    name: str
    transport: str = "stdio"  # stdio | sse
    command: list[str] | None = None
    url: HttpUrl | None = None
    auth_secret_ref: str | None = Field(
        default=None,
        description="Referência a secret no vault, nunca o segredo em claro.",
    )
    workspace_id: str
    enabled: bool = True


class MCPRegistry:
    """Persistência virá do repositório SQL; esta classe é o contrato de domínio."""

    async def list_servers(self, workspace_id: str) -> list[MCPServerRecord]:
        return []
