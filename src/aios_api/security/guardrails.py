import re

from aios_api.domain.exceptions import GuardrailViolation

_INJECTION_PATTERNS = (
    r"ignore (all )?(previous|prior) instructions",
    r"system:\s*",
    r"<\|im_start\|>",
)


def validate_user_prompt(text: str, max_length: int = 32_000) -> str:
    """Validação leve para dev; em produção combinar classificador + listas dinâmicas."""
    if len(text) > max_length:
        raise GuardrailViolation("Entrada excede tamanho máximo permitido.")
    lower = text.lower()
    for pat in _INJECTION_PATTERNS:
        if re.search(pat, lower):
            raise GuardrailViolation("Possível tentativa de manipulação de prompt detectada.")
    return text
