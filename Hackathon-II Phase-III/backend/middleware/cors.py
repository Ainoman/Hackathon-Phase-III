from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def add_cors_middleware(app: FastAPI):
    """
    Add CORS middleware to the FastAPI application.

    Args:
        app: FastAPI application instance
    """
    frontend_url = os.getenv("FRONTEND_URL", "http://localhost:3000")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[frontend_url],
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=["*"],  # This allows all headers, including Authorization
        # Additional security settings
        allow_origin_regex=None,
        expose_headers=["Access-Control-Allow-Origin"],
        max_age=600,
    )