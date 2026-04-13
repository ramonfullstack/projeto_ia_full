class DomainError(Exception):
    """Erro de regra de negócio."""


class NotFoundError(DomainError):
    pass


class AuthorizationError(DomainError):
    pass


class GuardrailViolation(DomainError):
    """Input/output bloqueado por política de segurança."""
