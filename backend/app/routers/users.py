from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database.database import get_db
from app.schemas.schemas import User, UserUpdate, Query, Feedback
from app.services.auth_service import AuthService
from app.services.user_service import UserService

router = APIRouter()

@router.get("/profile", response_model=User)
async def get_user_profile(
    current_user: User = Depends(AuthService.get_current_user)
):
    """Get current user profile"""
    return current_user

@router.put("/profile", response_model=User)
async def update_user_profile(
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Update user profile"""
    user_service = UserService(db)
    updated_user = user_service.update_user(current_user.id, user_update)
    return updated_user

@router.get("/queries", response_model=List[Query])
async def get_user_queries(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Get user's query history"""
    user_service = UserService(db)
    queries = user_service.get_user_queries(current_user.id, skip, limit)
    return queries

@router.get("/feedback", response_model=List[Feedback])
async def get_user_feedback(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Get user's feedback history"""
    user_service = UserService(db)
    feedback = user_service.get_user_feedback(current_user.id, skip, limit)
    return feedback

@router.get("/statistics")
async def get_user_statistics(
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Get user statistics and usage metrics"""
    user_service = UserService(db)
    stats = user_service.get_user_statistics(current_user.id)
    return stats

@router.delete("/account")
async def delete_user_account(
    db: Session = Depends(get_db),
    current_user: User = Depends(AuthService.get_current_user)
):
    """Delete user account and all associated data"""
    user_service = UserService(db)
    success = user_service.delete_user(current_user.id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete user account"
        )
    return {"message": "User account deleted successfully"}
