from fastapi import Request, status
from fastapi.responses import JSONResponse
from typing import Dict, Any
import logging
import traceback

from src.domain.exceptions import DomainException, ValidationException, EntityNotFoundException
from src.application.exceptions import (
    ApplicationException, 
    PipelineException, 
    TimeoutException,
    StreamingException
)
from src.infrastructure.exceptions import InfrastructureException, DatabaseException


logger = logging.getLogger(__name__)


class ErrorResponse:
    """Standardized error response model"""
    def __init__(self, message: str, error_code: str, error_details: Dict[str, Any]):
        self.message = message
        self.error_code = error_code
        self.error_details = error_details
    
    def to_dict(self) -> dict:
        return {
            "message": self.message,
            "error_code": self.error_code,
            "error_details": self.error_details
        }


class ErrorHandler:
    """Centralized error handling logic"""
    
    @staticmethod
    def create_error_response(
        exception: Exception,
        include_traceback: bool = True
    ) -> ErrorResponse:
        """Create standardized error response from exception"""
        
        if isinstance(exception, DomainException):
            error_details = exception.details.copy()
        else:
            error_details = {"type": type(exception).__name__}
        
        # Add traceback in development
        if include_traceback:
            error_details["traceback"] = traceback.format_exc()
        
        # Add any additional exception attributes
        if hasattr(exception, "__dict__"):
            for key, value in exception.__dict__.items():
                if key not in ["message", "code", "details"]:
                    error_details[key] = str(value)
        
        # Determine message and code
        if isinstance(exception, DomainException):
            message = exception.message
            code = exception.code
        else:
            message = str(exception)
            code = "INTERNAL_ERROR"
        
        return ErrorResponse(
            message=message,
            error_code=code,
            error_details=error_details
        )
    
    @staticmethod
    def get_status_code(exception: Exception) -> int:
        """Map exception to HTTP status code"""
        status_map = {
            ValidationException: status.HTTP_400_BAD_REQUEST,
            EntityNotFoundException: status.HTTP_404_NOT_FOUND,
            TimeoutException: status.HTTP_504_GATEWAY_TIMEOUT,
            DatabaseException: status.HTTP_503_SERVICE_UNAVAILABLE,
            PipelineException: status.HTTP_500_INTERNAL_SERVER_ERROR,
            StreamingException: status.HTTP_500_INTERNAL_SERVER_ERROR,
            InfrastructureException: status.HTTP_503_SERVICE_UNAVAILABLE,
            ApplicationException: status.HTTP_500_INTERNAL_SERVER_ERROR,
        }
        
        for exc_type, status_code in status_map.items():
            if isinstance(exception, exc_type):
                return status_code
        
        return status.HTTP_500_INTERNAL_SERVER_ERROR


def register_exception_handlers(app):
    """Register all exception handlers with FastAPI app"""
    
    @app.exception_handler(ValidationException)
    async def validation_exception_handler(request: Request, exc: ValidationException):
        logger.warning(f"Validation error: {exc.message}", extra={"details": exc.details})
        error_response = ErrorHandler.create_error_response(exc, include_traceback=False)
        return JSONResponse(
            status_code=ErrorHandler.get_status_code(exc),
            content=error_response.to_dict()
        )
    
    @app.exception_handler(EntityNotFoundException)
    async def not_found_exception_handler(request: Request, exc: EntityNotFoundException):
        logger.info(f"Entity not found: {exc.message}", extra={"details": exc.details})
        error_response = ErrorHandler.create_error_response(exc, include_traceback=False)
        return JSONResponse(
            status_code=ErrorHandler.get_status_code(exc),
            content=error_response.to_dict()
        )
    
    @app.exception_handler(PipelineException)
    async def pipeline_exception_handler(request: Request, exc: PipelineException):
        logger.error(f"Pipeline error: {exc.message}", exc_info=True, extra={"details": exc.details})
        error_response = ErrorHandler.create_error_response(exc)
        return JSONResponse(
            status_code=ErrorHandler.get_status_code(exc),
            content=error_response.to_dict()
        )
    
    @app.exception_handler(TimeoutException)
    async def timeout_exception_handler(request: Request, exc: TimeoutException):
        logger.error(f"Timeout error: {exc.message}", extra={"details": exc.details})
        error_response = ErrorHandler.create_error_response(exc, include_traceback=False)
        return JSONResponse(
            status_code=ErrorHandler.get_status_code(exc),
            content=error_response.to_dict()
        )
    
    @app.exception_handler(DomainException)
    async def domain_exception_handler(request: Request, exc: DomainException):
        logger.error(f"Domain error: {exc.message}", exc_info=True, extra={"details": exc.details})
        error_response = ErrorHandler.create_error_response(exc)
        return JSONResponse(
            status_code=ErrorHandler.get_status_code(exc),
            content=error_response.to_dict()
        )
    
    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception):
        logger.critical(f"Unhandled exception: {str(exc)}", exc_info=True)
        error_response = ErrorHandler.create_error_response(exc)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=error_response.to_dict()
        )
