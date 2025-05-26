"""
Simplified Environmental Guidelines Chatbot Backend for Testing
Minimal FastAPI server for frontend integration testing
"""

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uvicorn
from datetime import datetime, timedelta
import jwt
import hashlib

# Simple in-memory data stores for testing
users_db = {}
sessions_db = {}
messages_db = {}

# Configuration
SECRET_KEY = "environmental-chatbot-secret-key-dev-2025"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

# Pydantic models
class UserBase(BaseModel):
    email: str
    full_name: str
    preferred_language: str = "en"

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: str
    is_active: bool = True
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class ChatMessage(BaseModel):
    content: str
    role: str = "user"
    language: str = "en"

class ChatResponse(BaseModel):
    id: str
    content: str
    role: str
    timestamp: datetime

class ChatSession(BaseModel):
    id: str
    title: str
    language: str
    created_at: datetime
    updated_at: datetime

# Utility functions
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password: str, hashed_password: str) -> bool:
    return hash_password(password) == hashed_password

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        user = users_db.get(email)
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")
        return user
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

# FastAPI app
app = FastAPI(
    title="Environmental Guidelines LLM Chatbot",
    description="AI-powered chatbot for India's environmental guidelines and regulations",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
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
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# Authentication routes
@app.post("/auth/register", response_model=Dict[str, Any])
async def register(user: UserCreate):
    if user.email in users_db:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user_id = f"user_{len(users_db) + 1}"
    hashed_password = hash_password(user.password)
    
    user_data = {
        "id": user_id,
        "email": user.email,
        "full_name": user.full_name,
        "preferred_language": user.preferred_language,
        "hashed_password": hashed_password,
        "is_active": True,
        "created_at": datetime.now()
    }
    
    users_db[user.email] = user_data
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return {
        "user": UserResponse(**user_data),
        "token": access_token,
        "token_type": "bearer"
    }

@app.post("/auth/login", response_model=Dict[str, Any])
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["email"]}, expires_delta=access_token_expires
    )
    
    return {
        "user": UserResponse(**user),
        "token": access_token,
        "token_type": "bearer"
    }

@app.post("/auth/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    return {"message": "Successfully logged out"}

@app.get("/auth/me", response_model=UserResponse)
async def get_current_user_profile(current_user: dict = Depends(get_current_user)):
    return UserResponse(**current_user)

# Chat routes
@app.get("/chat/sessions", response_model=List[ChatSession])
async def get_chat_sessions(current_user: dict = Depends(get_current_user)):
    user_sessions = [s for s in sessions_db.values() if s["user_id"] == current_user["id"]]
    return [ChatSession(**session) for session in user_sessions]

@app.post("/chat/sessions", response_model=ChatSession)
async def create_chat_session(current_user: dict = Depends(get_current_user)):
    session_id = f"session_{len(sessions_db) + 1}"
    session_data = {
        "id": session_id,
        "title": "New Chat",
        "language": current_user.get("preferred_language", "en"),
        "user_id": current_user["id"],
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    sessions_db[session_id] = session_data
    return ChatSession(**session_data)

@app.get("/chat/sessions/{session_id}/messages", response_model=List[ChatResponse])
async def get_chat_messages(session_id: str, current_user: dict = Depends(get_current_user)):
    session = sessions_db.get(session_id)
    if not session or session["user_id"] != current_user["id"]:
        raise HTTPException(status_code=404, detail="Session not found")
    
    session_messages = [m for m in messages_db.values() if m["session_id"] == session_id]
    return [ChatResponse(**msg) for msg in session_messages]

@app.post("/chat/sessions/{session_id}/messages", response_model=ChatResponse)
async def send_message(
    session_id: str, 
    message: ChatMessage, 
    current_user: dict = Depends(get_current_user)
):
    session = sessions_db.get(session_id)
    if not session or session["user_id"] != current_user["id"]:
        raise HTTPException(status_code=404, detail="Session not found")
    
    # Store user message
    user_message_id = f"msg_{len(messages_db) + 1}"
    user_message_data = {
        "id": user_message_id,
        "session_id": session_id,
        "content": message.content,
        "role": "user",
        "timestamp": datetime.now()
    }
    messages_db[user_message_id] = user_message_data
    
    # Generate simple AI response
    ai_response_content = f"Thank you for your question about environmental guidelines. This is a demo response to: '{message.content}'. In a full implementation, this would be processed by our AI system to provide detailed information about India's environmental regulations."
    
    # Store AI response
    ai_message_id = f"msg_{len(messages_db) + 1}"
    ai_message_data = {
        "id": ai_message_id,
        "session_id": session_id,
        "content": ai_response_content,
        "role": "assistant",
        "timestamp": datetime.now()
    }
    messages_db[ai_message_id] = ai_message_data
    
    # Update session
    session["updated_at"] = datetime.now()
    if session["title"] == "New Chat" and len(message.content) > 0:
        session["title"] = message.content[:50] + ("..." if len(message.content) > 50 else "")
    
    return ChatResponse(**ai_message_data)

# Document routes (placeholder)
@app.get("/documents/stats")
async def get_document_stats():
    return {
        "total_documents": 17,
        "processed_documents": 17,
        "total_chunks": 1250,
        "last_updated": datetime.now().isoformat()
    }

if __name__ == "__main__":
    uvicorn.run(
        "main_simple:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
