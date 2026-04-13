from enum import StrEnum


class AgentRole(StrEnum):
    """Papéis do grafo multiagente (supervisor orquestra subagentes especializados)."""

    SUPERVISOR = "supervisor"
    PLANNER = "planner"
    RESEARCHER = "researcher"
    CODER = "coder"
    EVALUATOR = "evaluator"
    MEMORY = "memory"
    RETRIEVAL = "retrieval"
    TOOL_USE = "tool_use"
    CRITIC = "critic"


class ExecutionPhase(StrEnum):
    PLANNING = "planning"
    EXECUTION = "execution"
    REFLECTION = "reflection"
    HUMAN_REVIEW = "human_review"
    DONE = "done"
