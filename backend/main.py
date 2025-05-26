from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import uvicorn
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.startup import initialize_vector_store
from app.database.database import engine, get_db
from app.models import models
from app.routers import chat, auth, documents, users

# Create database tables
models.Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting up Environmental Guidelines Chatbot...")
    
    # Initialize vector store with documents
    await initialize_vector_store()
    
    yield
    
    # Shutdown
    print("Shutting down...")

app = FastAPI(
    title="Environmental Guidelines LLM Chatbot",
    description="AI-powered chatbot for India's environmental guidelines and regulations",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["authentication"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(documents.router, prefix="/documents", tags=["documents"])
app.include_router(users.router, prefix="/users", tags=["users"])

@app.get("/")
async def root():
    return {
        "message": "Environmental Guidelines LLM Chatbot API",
        "version": "1.0.0",
        "status": "active",
        "documentation": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": "2025-05-26T10:24:00Z"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
