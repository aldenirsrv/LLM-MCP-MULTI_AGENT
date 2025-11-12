from src.domain.exceptions import DomainException


class ApplicationException(DomainException):
    """Base exception for application layer"""
    def __init__(self, message: str, code: str = "APPLICATION_ERROR", details: dict = None):
        super().__init__(message, code, details)


class PipelineException(ApplicationException):
    """Raised when pipeline execution fails"""
    def __init__(self, message: str, details: dict = None):
        super().__init__(message, "PIPELINE_ERROR", details)


class TimeoutException(ApplicationException):
    """Raised when operation times out"""
    def __init__(self, operation: str, timeout: int):
        super().__init__(
            f"Operation '{operation}' timed out after {timeout}s",
            "TIMEOUT_ERROR",
            {"operation": operation, "timeout_seconds": timeout}
        )


class StreamingException(ApplicationException):
    """Raised during streaming operations"""
    def __init__(self, message: str, details: dict = None):
        super().__init__(message, "STREAMING_ERROR", details)
