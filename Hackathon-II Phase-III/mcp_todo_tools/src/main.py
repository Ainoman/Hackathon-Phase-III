from fastapi import FastAPI
from src.api.chat_router import router as chat_router
from src.database import engine
from src.models.conversation import SessionEntity, InteractionEntity  # Import models for table creation

app = FastAPI(
    title="AI Task Agent API",
    description="An AI-powered task management assistant that interprets natural language commands",
    version="1.0.0"
)

# Create database tables
@app.on_event("startup")
def startup_event():
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(bind=engine)

# Include API routes
app.include_router(chat_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "AI Task Agent API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)