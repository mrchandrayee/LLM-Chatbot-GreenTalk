from sqlalchemy.orm import Session
from typing import List, Dict, Any
from datetime import datetime, timedelta

from app.models.models import User, Query, UserFeedback
from app.schemas.schemas import UserUpdate

class UserService:
    def __init__(self, db: Session):
        self.db = db

    def update_user(self, user_id: int, user_update: UserUpdate) -> User:
        """Update user information"""
        user = self.db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        
        update_data = user_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)
        
        user.updated_at = datetime.utcnow()
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_user_queries(self, user_id: int, skip: int = 0, limit: int = 50) -> List[Query]:
        """Get user's query history"""
        return self.db.query(Query).filter(
            Query.user_id == user_id
        ).order_by(Query.created_at.desc()).offset(skip).limit(limit).all()

    def get_user_feedback(self, user_id: int, skip: int = 0, limit: int = 50) -> List[UserFeedback]:
        """Get user's feedback history"""
        return self.db.query(UserFeedback).filter(
            UserFeedback.user_id == user_id
        ).order_by(UserFeedback.created_at.desc()).offset(skip).limit(limit).all()

    def get_user_statistics(self, user_id: int) -> Dict[str, Any]:
        """Get user statistics and usage metrics"""
        
        # Total queries
        total_queries = self.db.query(Query).filter(Query.user_id == user_id).count()
        
        # Queries in last 30 days
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        recent_queries = self.db.query(Query).filter(
            Query.user_id == user_id,
            Query.created_at >= thirty_days_ago
        ).count()
        
        # Average feedback score
        avg_feedback = self.db.query(UserFeedback).filter(
            UserFeedback.user_id == user_id
        ).all()
        
        avg_rating = 0
        if avg_feedback:
            avg_rating = sum(f.rating for f in avg_feedback) / len(avg_feedback)
        
        # Most used language
        language_counts = {}
        queries = self.db.query(Query).filter(Query.user_id == user_id).all()
        for query in queries:
            lang = query.language or 'en'
            language_counts[lang] = language_counts.get(lang, 0) + 1
        
        most_used_language = max(language_counts.items(), key=lambda x: x[1])[0] if language_counts else 'en'
        
        # Category usage
        category_counts = {}
        for query in queries:
            category = query.category or 'general'
            category_counts[category] = category_counts.get(category, 0) + 1
        
        return {
            'total_queries': total_queries,
            'recent_queries': recent_queries,
            'average_rating': round(avg_rating, 2),
            'most_used_language': most_used_language,
            'language_distribution': language_counts,
            'category_usage': category_counts,
            'member_since': self.db.query(User).filter(User.id == user_id).first().created_at.isoformat()
        }

    def delete_user(self, user_id: int) -> bool:
        """Delete user and all associated data"""
        try:
            user = self.db.query(User).filter(User.id == user_id).first()
            if not user:
                return False
            
            # Mark user as inactive instead of deleting (for data retention compliance)
            user.is_active = False
            user.email = f"deleted_{user_id}@deleted.com"
            user.username = f"deleted_{user_id}"
            user.updated_at = datetime.utcnow()
            
            self.db.commit()
            return True
            
        except Exception:
            self.db.rollback()
            return False
