from typing import Any, Protocol, runtime_checkable

from pydantic import BaseModel, Field


class MCPToolCall(BaseModel):
    server_id: str
    name: str
    arguments: dict[str, Any] = Field(default_factory=dict)
    trace_id: str | None = None


class MCPToolResult(BaseModel):
    content: list[dict[str, Any]] = Field(default_factory=list)
    is_error: bool = False


@runtime_checkable
class MCPClientPort(Protocol):
    """Abstração sobre servidores MCP (stdio/SSE); implementação em infrastructure."""

    async def list_tools(self, server_id: str) -> list[dict[str, Any]]: ...

    async def call_tool(self, call: MCPToolCall) -> MCPToolResult: ...
