
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserSignup(BaseModel):
    """User model for signup requests"""
    name: str
    email: EmailStr
    password: str
    skills: Optional[list[str]] = []
    role: Optional[str] = "user"

class UserResponse(BaseModel):
    """User model for API responses"""
    id: str
    name: str
    email: str
    skills: list[str] = []
    role: str = "user"
    created_at: datetime
    updated_at: datetime
    profile_complete: bool = False

class UserUpdate(BaseModel):
    """User model for update requests"""
    name: Optional[str] = None
    phone: Optional[str] = None
    skills: Optional[list[str]] = None
    role: Optional[str] = None

# Keep the original User model for backward compatibility
class User(BaseModel):
    id: Optional[str]
    name: str
    email: EmailStr
    password: str
    skills: Optional[list[str]] = []
    role: Optional[str] = None
