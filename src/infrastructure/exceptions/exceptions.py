"""Infrastructure-level exceptions"""
from src.domain.exceptions import  DomainException


class InfrastructureException(DomainException):
    """Base exception for infrastructure layer"""
    def __init__(self, message: str, code: str = "INFRASTRUCTURE_ERROR", details: dict = None):
        super().__init__(message, code, details)


class DatabaseException(InfrastructureException):
    """Raised when database operations fail"""
    def __init__(self, message: str, details: dict = None):
        super().__init__(message, "DATABASE_ERROR", details)


class ExternalServiceException(InfrastructureException):
    """Raised when external service calls fail"""
    def __init__(self, service: str, message: str, details: dict = None):
        details = details or {}
        details["service"] = service
        super().__init__(message, "EXTERNAL_SERVICE_ERROR", details)
