from typing import Any, Dict, Optional


class DomainException(Exception):
    """Base exception for domain layer"""
    def __init__(self, message: str, code: str = "DOMAIN_ERROR", details: Optional[Dict[str, Any]] = None):
        self.message = message
        self.code = code
        self.details = details or {}
        super().__init__(self.message)


class ValidationException(DomainException):
    """Raised when validation fails"""
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(message, "VALIDATION_ERROR", details)


class EntityNotFoundException(DomainException):
    """Raised when entity is not found"""
    def __init__(self, entity: str, identifier: str):
        super().__init__(
            f"{entity} not found: {identifier}",
            "NOT_FOUND",
            {"entity": entity, "identifier": identifier}
        )
