#!/usr/bin/env python3
"""
Diagnostic script to fix import issues
Run: python fix_imports.py
"""
import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def check_file(filepath):
    """Check if file exists and show its content"""
    path = project_root / filepath
    print(f"\n{'='*60}")
    print(f"Checking: {filepath}")
    print(f"Full path: {path}")
    print(f"{'='*60}")
    
    if not path.exists():
        print(f"❌ FILE DOES NOT EXIST!")
        return False
    
    if path.stat().st_size == 0:
        print(f"❌ FILE IS EMPTY!")
        return False
    
    print(f"✅ File exists ({path.stat().st_size} bytes)")
    print("\nContent preview:")
    print("-" * 60)
    try:
        with open(path, 'r') as f:
            content = f.read()
            all_lines = content.split('\n')
            lines = all_lines[:20]  # First 20 lines
            for i, line in enumerate(lines, 1):
                print(f"{i:3d} | {line}")
            if len(all_lines) > 20:
                remaining = len(all_lines) - 20
                print(f"... ({remaining} more lines)")
    except Exception as e:
        print(f"❌ ERROR reading file: {e}")
        return False
    
    return True

def create_domain_exceptions():
    """Create the domain exceptions file"""
    content = '''"""Domain-level exceptions"""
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
    
    path = project_root / "src" / "domain" / "exceptions" / "__init__.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w') as f:
        f.write(content)
    
    print(f"✅ Created: {path}")

def create_application_exceptions():
    """Create the application exceptions file"""
    content = '''"""Application-level exceptions"""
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


__all__ = [
    "ApplicationException",
    "PipelineException", 
    "TimeoutException",
    "StreamingException"
]
'''
    
    path = project_root / "src" / "application" / "exceptions" / "__init__.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w') as f:
        f.write(content)
    
    print(f"✅ Created: {path}")

def test_imports():
    """Test if imports work"""
    print("\n" + "="*60)
    print("TESTING IMPORTS")
    print("="*60)
    
    try:
        from src.domain.exceptions import DomainException, ValidationException, EntityNotFoundException
        print("✅ Domain exceptions imported successfully")
        print(f"   - DomainException: {DomainException}")
        print(f"   - ValidationException: {ValidationException}")
        print(f"   - EntityNotFoundException: {EntityNotFoundException}")
        
        # Test creating an instance
        exc = ValidationException("Test message", {"field": "test"})
        print(f"   - Test instance: {exc.message}, code: {exc.code}")
        
    except ImportError as e:
        print(f"❌ Failed to import domain exceptions:")
        print(f"   {e}")
        return False
    
    try:
        from src.application.exceptions import ApplicationException, PipelineException
        print("✅ Application exceptions imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import application exceptions:")
        print(f"   {e}")
        return False
    
    return True

def main():
    print("🔍 IMPORT DIAGNOSTICS TOOL")
    print("="*60)
    
    # Check current files
    files_to_check = [
        "src/domain/exceptions/__init__.py",
        "src/application/exceptions/__init__.py",
        "src/presentation/error_handlers/error_handlers.py",
    ]
    
    for filepath in files_to_check:
        check_file(filepath)
    
    # Ask to recreate files
    print("\n" + "="*60)
    response = input("\n🔧 Do you want to recreate the exception files? (yes/no): ")
    
    if response.lower() in ['yes', 'y']:
        print("\n🔨 Creating exception files...")
        create_domain_exceptions()
        create_application_exceptions()
        
        # Test imports
        if test_imports():
            print("\n✅ SUCCESS! All imports working correctly!")
            print("\n📝 Next steps:")
            print("   1. Restart your uvicorn server")
            print("   2. Test your API endpoints")
        else:
            print("\n❌ Imports still failing. Check the errors above.")
    else:
        print("\n⏭️  Skipped file creation")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()