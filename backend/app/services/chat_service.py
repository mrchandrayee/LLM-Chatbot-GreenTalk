from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime

from app.models.models import ChatSession, Message, Query, UserFeedback
from app.schemas.schemas import ChatSessionCreate, FeedbackCreate

class ChatService:
    def __init__(self, db: Session):
        self.db = db

    def create_session(self, session_data: ChatSessionCreate, user_id: Optional[int] = None) -> ChatSession:
        """Create a new chat session"""
        session_id = str(uuid.uuid4())
        
        db_session = ChatSession(
            id=session_id,
            user_id=user_id,
            title=session_data.title,
            language=session_data.language
        )
        
        self.db.add(db_session)
        self.db.commit()
        self.db.refresh(db_session)
        return db_session

    def get_session(self, session_id: str, user_id: Optional[int] = None) -> Optional[ChatSession]:
        """Get a chat session by ID"""
        query = self.db.query(ChatSession).filter(ChatSession.id == session_id)
        
        if user_id:
            query = query.filter(ChatSession.user_id == user_id)
        
        return query.first()

    def get_session_with_messages(self, session_id: str, user_id: Optional[int] = None) -> Optional[ChatSession]:
        """Get a chat session with all its messages"""
        session = self.get_session(session_id, user_id)
        if session:
            # Load messages
            messages = self.db.query(Message).filter(
                Message.chat_session_id == session_id
            ).order_by(Message.created_at).all()
            session.messages = messages
        return session

    def get_user_sessions(self, user_id: int, skip: int = 0, limit: int = 50) -> List[ChatSession]:
        """Get all chat sessions for a user"""
        return self.db.query(ChatSession).filter(
            ChatSession.user_id == user_id,
            ChatSession.is_active == True
        ).order_by(ChatSession.updated_at.desc()).offset(skip).limit(limit).all()

    def add_message(
        self, 
        session_id: str, 
        content: str, 
        role: str, 
        language: str = "en", 
        metadata: Dict[str, Any] = None
    ) -> Message:
        """Add a message to a chat session"""
        message = Message(
            chat_session_id=session_id,
            content=content,
            role=role,
            language=language,
            metadata=metadata
        )
        
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        
        # Update session timestamp
        session = self.get_session(session_id)
        if session:
            session.updated_at = datetime.utcnow()
            self.db.commit()
        
        return message

    def get_conversation_history(self, session_id: str, limit: int = 10) -> List[Dict[str, str]]:
        """Get conversation history for a session"""
        messages = self.db.query(Message).filter(
            Message.chat_session_id == session_id
        ).order_by(Message.created_at.desc()).limit(limit).all()
        
        # Reverse to get chronological order
        messages.reverse()
        
        history = []
        for message in messages:
            history.append({
                "role": message.role,
                "content": message.content,
                "timestamp": message.created_at.isoformat()
            })
        
        return history

    def delete_session(self, session_id: str, user_id: Optional[int] = None) -> bool:
        """Delete a chat session"""
        session = self.get_session(session_id, user_id)
        if not session:
            return False
        
        session.is_active = False
        self.db.commit()
        return True

    def log_query(
        self,
        user_id: Optional[int],
        question: str,
        answer: str,
        language: str,
        sources: List[Dict[str, Any]],
        confidence_score: Optional[float],
        response_time: float
    ) -> Query:
        """Log a query for analytics"""
        query = Query(
            user_id=user_id,
            question=question,
            answer=answer,
            language=language,
            sources=sources,
            confidence_score=str(confidence_score) if confidence_score else None,
            response_time=str(response_time)
        )
        
        self.db.add(query)
        self.db.commit()
        self.db.refresh(query)
        return query

    def create_feedback(self, feedback_data: FeedbackCreate, user_id: Optional[int] = None) -> UserFeedback:
        """Create user feedback"""
        feedback = UserFeedback(
            user_id=user_id,
            query_id=feedback_data.query_id,
            rating=feedback_data.rating,
            feedback_text=feedback_data.feedback_text,
            feedback_type=feedback_data.feedback_type
        )
        
        self.db.add(feedback)
        self.db.commit()
        self.db.refresh(feedback)
        
        # Update query feedback score if query_id provided
        if feedback_data.query_id:
            query = self.db.query(Query).filter(Query.id == feedback_data.query_id).first()
            if query:
                query.feedback_score = feedback_data.rating
                self.db.commit()
        
        return feedback
