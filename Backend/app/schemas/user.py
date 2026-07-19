from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas.user import UserResponse, UserCreate
from app.models.user import User  # Will create next

router = APIRouter()

# Temporary in-memory storage (replace with database later)
fake_users_db = []
user_id_counter = 1

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    """Create a new user"""
    global user_id_counter

    # Check if user exists (simple example)
    for existing_user in fake_users_db:
        if existing_user["email"] == user.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

    # Create user
    new_user = {
        "id": user_id_counter,
        "email": user.email,
        "username": user.username,
        "password": user.password,  # In real app: hash this!
        "is_active": True,
        "created_at": datetime.utcnow()
    }
    fake_users_db.append(new_user)
    user_id_counter += 1

    return new_user

@router.get("/", response_model=List[UserResponse])
async def get_users():
    """Get all users"""
    return [
        {k: v for k, v in user.items() if k != "password"}
        for user in fake_users_db
    ]

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    """Get a specific user"""
    for user in fake_users_db:
        if user["id"] == user_id:
            return {k: v for k, v in user.items() if k != "password"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )
