"""
Custom exceptions for the AI Task Agent application
"""


class TaskAgentException(Exception):
    """Base exception class for the AI Task Agent"""
    def __init__(self, message: str, error_code: str = None, status_code: int = 500):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.status_code = status_code

    def __str__(self):
        if self.error_code:
            return f"[{self.error_code}] {self.message}"
        return self.message


class AuthenticationError(TaskAgentException):
    """Raised when authentication fails"""
    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, "AUTH_ERROR", 401)


class AuthorizationError(TaskAgentException):
    """Raised when user is not authorized to perform an action"""
    def __init__(self, message: str = "Not authorized to perform this action"):
        super().__init__(message, "AUTHORIZATION_ERROR", 403)


class ValidationError(TaskAgentException):
    """Raised when input validation fails"""
    def __init__(self, message: str = "Validation failed"):
        super().__init__(message, "VALIDATION_ERROR", 400)


class ResourceNotFoundError(TaskAgentException):
    """Raised when a requested resource is not found"""
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, "RESOURCE_NOT_FOUND", 404)


class RateLimitExceededError(TaskAgentException):
    """Raised when rate limit is exceeded"""
    def __init__(self, message: str = "Rate limit exceeded"):
        super().__init__(message, "RATE_LIMIT_EXCEEDED", 429)


class ToolExecutionError(TaskAgentException):
    """Raised when an MCP tool execution fails"""
    def __init__(self, message: str = "Tool execution failed"):
        super().__init__(message, "TOOL_EXECUTION_ERROR", 500)


class SessionExpiredError(TaskAgentException):
    """Raised when a session has expired"""
    def __init__(self, message: str = "Session has expired"):
        super().__init__(message, "SESSION_EXPIRED", 401)


class IntentRecognitionError(TaskAgentException):
    """Raised when intent recognition fails"""
    def __init__(self, message: str = "Could not recognize intent"):
        super().__init__(message, "INTENT_RECOGNITION_ERROR", 400)


class ParameterExtractionError(TaskAgentException):
    """Raised when parameter extraction fails"""
    def __init__(self, message: str = "Could not extract parameters"):
        super().__init__(message, "PARAMETER_EXTRACTION_ERROR", 400)


class DatabaseConnectionError(TaskAgentException):
    """Raised when there's a database connection issue"""
    def __init__(self, message: str = "Database connection error"):
        super().__init__(message, "DATABASE_CONNECTION_ERROR", 500)


class ConfigurationError(TaskAgentException):
    """Raised when there's a configuration issue"""
    def __init__(self, message: str = "Configuration error"):
        super().__init__(message, "CONFIGURATION_ERROR", 500)


class SecurityViolationError(TaskAgentException):
    """Raised when a security violation occurs"""
    def __init__(self, message: str = "Security violation detected"):
        super().__init__(message, "SECURITY_VIOLATION", 403)


# Exception handling utilities
def handle_exception(exception: Exception) -> TaskAgentException:
    """
    Convert a generic exception to an appropriate TaskAgentException
    """
    if isinstance(exception, TaskAgentException):
        return exception

    # Handle common Python exceptions
    if isinstance(exception, ValueError):
        return ValidationError(str(exception))
    elif isinstance(exception, KeyError):
        return ResourceNotFoundError(f"Key not found: {str(exception)}")
    elif isinstance(exception, IndexError):
        return ResourceNotFoundError(f"Index out of bounds: {str(exception)}")
    elif isinstance(exception, TypeError):
        return ValidationError(f"Type error: {str(exception)}")
    elif isinstance(exception, AttributeError):
        return ValidationError(f"Attribute error: {str(exception)}")
    else:
        # For unexpected exceptions, wrap in a generic error
        return TaskAgentException(
            f"Unexpected error occurred: {str(exception)}",
            "UNEXPECTED_ERROR",
            500
        )


def format_exception_response(exception: TaskAgentException) -> dict:
    """
    Format an exception for API response
    """
    return {
        "success": False,
        "error": {
            "code": exception.error_code,
            "message": exception.message,
            "status_code": exception.status_code
        }
    }