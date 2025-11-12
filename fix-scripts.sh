Or use this simpler direct fix script:
bash# Create a simpler fix script
cat > quick_fix.py << 'SCRIPT'
#!/usr/bin/env python3
"""Quick fix for exception imports"""
import os
from pathlib import Path

# Domain exceptions
domain_content = '''"""Domain-level exceptions"""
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


__all__ = ["DomainException", "ValidationException", "EntityNotFoundException"]
'''

# Application exceptions
app_content = '''"""Application-level exceptions"""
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


__all__ = ["ApplicationException", "PipelineException", "TimeoutException", "StreamingException"]
'''

# Create files
domain_path = Path("src/domain/exceptions/__init__.py")
domain_path.parent.mkdir(parents=True, exist_ok=True)
domain_path.write_text(domain_content)
print(f"✅ Created: {domain_path}")

app_path = Path("src/application/exceptions/__init__.py")
app_path.parent.mkdir(parents=True, exist_ok=True)
app_path.write_text(app_content)
print(f"✅ Created: {app_path}")

# Test import
try:
    from src.domain.exceptions import DomainException
    print("✅ Import test successful!")
except Exception as e:
    print(f"❌ Import failed: {e}")
SCRIPT

# Run it
python quick_fix.py