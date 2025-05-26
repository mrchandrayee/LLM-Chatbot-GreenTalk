from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid

from app.database.database import get_db
from app.schemas.schemas import (
    ChatRequest, ChatResponse, ChatSession, ChatSessionCreate, 
    Message, User, FeedbackCreate
)
from app.services.auth_service import AuthService
from app.services.chat_service import ChatService
from app.services.llm_service import LLMService
from app.utils.rate_limiter import RateLimiter

router = APIRouter()
rate_limiter = RateLimiter()

@router.post("/", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(AuthService.get_current_user_optional)
):
    """Send a message to the chatbot"""
    
    # Rate limiting
    user_id = current_user.id if current_user else "anonymous"
    if not rate_limiter.is_allowed(user_id):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded. Please try again later."
        )
    
    chat_service = ChatService(db)
    llm_service = LLMService()
    
    try:
        # Get or create chat session
        if request.session_id:
            session = chat_service.get_session(request.session_id, current_user.id if current_user else None)
            if not session:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Chat session not found"
                )
        else:
            session_data = ChatSessionCreate(
                title=request.message[:50] + "..." if len(request.message) > 50 else request.message,
                language=request.language
            )
            session = chat_service.create_session(session_data, current_user.id if current_user else None)
        
        # Save user message
        user_message = chat_service.add_message(
            session.id, request.message, "user", request.language
        )
        
        # Generate response using LLM
        response_data = await llm_service.generate_response(
            question=request.message,
            language=request.language,
            user_type=request.user_type,
            conversation_history=chat_service.get_conversation_history(session.id)
        )
        
        # Save assistant response
        assistant_message = chat_service.add_message(
            session.id, 
            response_data["response"], 
            "assistant", 
            request.language,
            metadata={
                "sources": response_data.get("sources", []),
                "confidence_score": response_data.get("confidence_score"),
                "response_time": response_data.get("response_time")
            }
        )
        
        # Log query for analytics (background task)
        if current_user:
            background_tasks.add_task(
                chat_service.log_query,
                current_user.id,
                request.message,
                response_data["response"],
                request.language,
                response_data.get("sources", []),
                response_data.get("confidence_score"),
                response_data.get("response_time")
            )
        
        return ChatResponse(
            response=response_data["response"],
            session_id=session.id,
            sources=response_data.get("sources", []),
            confidence_score=response_data.get("confidence_score"),
            response_time=response_data.get("response_time", 0),
            language=request.language
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing chat request: {str(e)}"
        )

@router.get("/sessions", response_model=List[ChatSession])
async def get_chat_sessions(
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Get user's chat sessions"""
    chat_service = ChatService(db)
    return chat_service.get_user_sessions(current_user.id)

@router.get("/sessions/{session_id}", response_model=ChatSession)
async def get_chat_session(
    session_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Get a specific chat session with messages"""
    chat_service = ChatService(db)
    session = chat_service.get_session_with_messages(session_id, current_user.id)
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat session not found"
        )
    return session

@router.post("/sessions", response_model=ChatSession)
async def create_chat_session(
    session_data: ChatSessionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Create a new chat session"""
    chat_service = ChatService(db)
    return chat_service.create_session(session_data, current_user.id)

@router.delete("/sessions/{session_id}")
async def delete_chat_session(
    session_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Delete a chat session"""
    chat_service = ChatService(db)
    success = chat_service.delete_session(session_id, current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat session not found"
        )
    return {"message": "Chat session deleted successfully"}

@router.post("/feedback")
async def submit_feedback(
    feedback: FeedbackCreate,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(AuthService.get_current_user_optional)
):
    """Submit feedback for a chat response"""
    chat_service = ChatService(db)
    feedback_record = chat_service.create_feedback(
        feedback, current_user.id if current_user else None
    )
    return {"message": "Feedback submitted successfully", "id": feedback_record.id}

@router.get("/languages")
async def get_supported_languages():
    """Get list of supported languages"""
    from app.core.config import settings
    
    languages = [
        {"code": "en", "name": "English", "native_name": "English"},
        {"code": "hi", "name": "Hindi", "native_name": "हिन्दी"},
        {"code": "bn", "name": "Bengali", "native_name": "বাংলা"},
        {"code": "ta", "name": "Tamil", "native_name": "தமிழ்"},
        {"code": "te", "name": "Telugu", "native_name": "తెలుగు"},
        {"code": "mr", "name": "Marathi", "native_name": "मराठी"},
        {"code": "gu", "name": "Gujarati", "native_name": "ગુજરાતી"},
        {"code": "kn", "name": "Kannada", "native_name": "ಕನ್ನಡ"},
        {"code": "ml", "name": "Malayalam", "native_name": "മലയാളം"},
        {"code": "pa", "name": "Punjabi", "native_name": "ਪੰਜਾਬੀ"},
    ]
    
    return {
        "supported_languages": [
            lang for lang in languages 
            if lang["code"] in settings.SUPPORTED_LANGUAGES
        ]
    }
