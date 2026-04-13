from typing import Any

from pydantic import BaseModel, Field


class SkillIOSchema(BaseModel):
    json_schema: dict[str, Any] = Field(default_factory=dict)


class SkillManifest(BaseModel):
    name: str
    version: str
    description: str
    inputs: SkillIOSchema = Field(default_factory=SkillIOSchema)
    outputs: SkillIOSchema = Field(default_factory=SkillIOSchema)
    permissions: list[str] = Field(default_factory=list)
    dependencies: list[str] = Field(default_factory=list)
    execution_policy: dict[str, Any] = Field(default_factory=dict)
