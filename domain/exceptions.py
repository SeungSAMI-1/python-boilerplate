class DomainError(Exception):
    """Base domain exception."""


class NotFoundError(DomainError):
    """Raised when a resource cannot be found."""


class JobNotFoundError(DomainError):
    """Raised when a batch job cannot be found."""
