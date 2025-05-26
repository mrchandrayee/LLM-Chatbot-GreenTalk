from pydantic import BaseModel, EmailStr, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

# User Schemas
class UserType(str, Enum):
    INDIVIDUAL = "individual"
    BUSINESS = "business"
    GOVERNMENT = "government"
    NGO = "ngo"
    EDUCATIONAL = "educational"

class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None
    user_type: UserType = UserType.INDIVIDUAL
    preferred_language: str = "en"

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    user_type: Optional[UserType] = None
    preferred_language: Optional[str] = None

class User(UserBase):
    id: int
    is_active: bool
    is_verified: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Authentication Schemas
class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
    user: User

class TokenData(BaseModel):
    username: Optional[str] = None

# Chat Schemas
class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

class MessageCreate(BaseModel):
    content: str
    role: MessageRole = MessageRole.USER
    language: str = "en"

class Message(BaseModel):
    id: int
    content: str
    role: str
    language: str
    metadata: Optional[Dict[str, Any]] = None
    created_at: datetime

    class Config:
        from_attributes = True

class ChatSessionCreate(BaseModel):
    title: Optional[str] = "New Chat"
    language: str = "en"

class ChatSession(BaseModel):
    id: str
    title: str
    language: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
    messages: List[Message] = []

    class Config:
        from_attributes = True

# Chat Request/Response
class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    language: str = "en"
    user_type: Optional[UserType] = UserType.INDIVIDUAL

class ChatResponse(BaseModel):
    response: str
    session_id: str
    sources: List[Dict[str, Any]] = []
    confidence_score: Optional[float] = None
    response_time: float
    language: str

# Document Schemas
class DocumentType(str, Enum):
    ACT = "act"
    RULE = "rule"
    GUIDELINE = "guideline"
    STANDARD = "standard"
    POLICY = "policy"

class DocumentCategory(str, Enum):
    AIR = "air"
    WATER = "water"
    WASTE = "waste"
    WILDLIFE = "wildlife"
    FOREST = "forest"
    BIODIVERSITY = "biodiversity"
    CLIMATE = "climate"
    POLLUTION = "pollution"
    GENERAL = "general"

class DocumentBase(BaseModel):
    title: str
    filename: str
    document_type: DocumentType
    category: DocumentCategory
    description: Optional[str] = None
    source_url: Optional[str] = None
    effective_date: Optional[datetime] = None

class Document(DocumentBase):
    id: int
    file_path: str
    is_active: bool
    last_updated: datetime
    created_at: datetime

    class Config:
        from_attributes = True

# Query Schemas
class QueryCreate(BaseModel):
    question: str
    language: str = "en"
    category: Optional[str] = None

class Query(BaseModel):
    id: int
    question: str
    answer: str
    language: str
    category: Optional[str] = None
    confidence_score: Optional[str] = None
    sources: Optional[List[Dict[str, Any]]] = None
    response_time: Optional[str] = None
    feedback_score: Optional[int] = None
    created_at: datetime

    class Config:
        from_attributes = True

# Feedback Schemas
class FeedbackCreate(BaseModel):
    query_id: Optional[int] = None
    rating: int
    feedback_text: Optional[str] = None
    feedback_type: str = "response_quality"

    @validator('rating')
    def rating_must_be_valid(cls, v):
        if v < 1 or v > 5:
            raise ValueError('Rating must be between 1 and 5')
        return v

class Feedback(BaseModel):
    id: int
    rating: int
    feedback_text: Optional[str] = None
    feedback_type: str
    created_at: datetime

    class Config:
        from_attributes = True

# Language Support
class LanguageSupport(BaseModel):
    code: str
    name: str
    native_name: str
    supported: bool = True

# System Health
class HealthCheck(BaseModel):
    status: str
    timestamp: datetime
    version: str
    database_status: str
    vector_store_status: str
