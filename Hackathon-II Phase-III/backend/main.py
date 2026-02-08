from fastapi import FastAPI
from sqlmodel import SQLModel
from .database import engine
from .routes import tasks
from .middleware.cors import add_cors_middleware
from .routes.auth import router as auth_router
from .schemas import ErrorResponse
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app instance
app = FastAPI(title="Todo API", version="1.0.0")

# Add CORS middleware
add_cors_middleware(app)

# Include routes
app.include_router(tasks.router, prefix="/api", tags=["tasks"])
app.include_router(auth_router, prefix="/api", tags=["auth"])

@app.on_event("startup")
async def startup():
    """Create database tables on startup."""
    SQLModel.metadata.create_all(bind=engine)

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

# Global exception handlers
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    """
    Handle HTTP exceptions globally.

    Args:
        request: The request that caused the exception
        exc: The HTTP exception

    Returns:
        JSON response with error details following ErrorResponse schema
    """
    error_response = ErrorResponse(
        detail=exc.detail,
        status_code=exc.status_code
    )
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response.dict()
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    """
    Handle validation errors globally.

    Args:
        request: The request that caused the validation error
        exc: The validation exception

    Returns:
        JSON response with error details following ErrorResponse schema
    """
    error_response = ErrorResponse(
        detail=f"Validation error: {exc}",
        status_code=422
    )
    return JSONResponse(
        status_code=422,
        content=error_response.dict()
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """
    Handle general exceptions globally.

    Args:
        request: The request that caused the exception
        exc: The general exception

    Returns:
        JSON response with error details following ErrorResponse schema
    """
    from .utils.logger import log_error
    log_error(exc, f"General exception in {request.method} {request.url}")

    error_response = ErrorResponse(
        detail="Internal server error",
        status_code=500
    )
    return JSONResponse(
        status_code=500,
        content=error_response.dict()
    )