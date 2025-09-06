from fastapi import APIRouter, HTTPException, Depends
from app.models.user import User, UserSignup, UserResponse, UserUpdate
from app.db.mongo import users_collection
from typing import Optional
import uuid
from datetime import datetime
import bcrypt

router = APIRouter()

# Helper functions for password hashing
def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

@router.post("/signup", response_model=dict)
async def signup(user: UserSignup):
    if users_collection is None:
        raise HTTPException(status_code=500, detail="Database connection not available")
    
    # Check if user already exists
    existing = await users_collection.find_one({"email": user.email})
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")
    
    # Hash the password
    hashed_password = hash_password(user.password)
    
    # Create new user document
    new_user = {
        "email": user.email,
        "password": hashed_password,
        "name": user.name,
        "phone": "",
        "skills": user.skills,
        "role": user.role,
        "created_at": datetime.now(),
        "updated_at": datetime.now(),
        "profile_complete": False
    }
    
    # Insert user into MongoDB
    result = await users_collection.insert_one(new_user)
    
    return {
        "message": "User registered successfully",
        "user_id": str(result.inserted_id),
        "email": new_user["email"]
    }

@router.post("/login")
async def login(email: str, password: str):
    if users_collection is None:
        raise HTTPException(status_code=500, detail="Database connection not available")
    
    # Find user by email
    user = await users_collection.find_one({"email": email})
    if not user or not verify_password(password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    return {
        "message": "Login successful",
        "user_id": str(user["_id"]),
        "email": user["email"],
        "name": user["name"],
        "profile_complete": user.get("profile_complete", False)
    }

@router.get("/profile/{user_id}", response_model=dict)
async def get_profile(user_id: str):
    if users_collection is None:
        raise HTTPException(status_code=500, detail="Database connection not available")
    
    # Convert string ID to ObjectId
    from bson import ObjectId
    try:
        user_object_id = ObjectId(user_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid user ID format")
    
    user = await users_collection.find_one({"_id": user_object_id})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Remove password from response
    user_data = {k: v for k, v in user.items() if k != "password"}
    user_data["id"] = str(user_data["_id"])
    del user_data["_id"]
    
    return {"profile": user_data}

@router.put("/profile/{user_id}")
async def update_profile(user_id: str, name: Optional[str] = None, phone: Optional[str] = None):
    if users_collection is None:
        raise HTTPException(status_code=500, detail="Database connection not available")
    
    # Convert string ID to ObjectId
    from bson import ObjectId
    try:
        user_object_id = ObjectId(user_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid user ID format")
    
    # Check if user exists
    user = await users_collection.find_one({"_id": user_object_id})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Prepare update data
    update_data = {"updated_at": datetime.now()}
    if name:
        update_data["name"] = name
    if phone:
        update_data["phone"] = phone
    
    # Update user in MongoDB
    await users_collection.update_one(
        {"_id": user_object_id},
        {"$set": update_data}
    )
    
    # Get updated user
    updated_user = await users_collection.find_one({"_id": user_object_id})
    updated_user["id"] = str(updated_user["_id"])
    del updated_user["_id"]
    
    return {"message": "Profile updated successfully", "profile": updated_user}

@router.post("/logout")
async def logout():
    return {"message": "Logged out successfully"}

@router.post("/forgot-password")
async def forgot_password(email: str):
    if users_collection is None:
        raise HTTPException(status_code=500, detail="Database connection not available")
    
    user = await users_collection.find_one({"email": email})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Generate reset token (in production, use proper JWT tokens)
    reset_token = f"reset_{uuid.uuid4().hex[:8]}"
    
    # Store reset token in database (in production, add expiration)
    await users_collection.update_one(
        {"email": email},
        {"$set": {"reset_token": reset_token, "reset_token_expires": datetime.now()}}
    )
    
    return {
        "message": "Password reset link sent to your email",
        "reset_token": reset_token
    }

@router.post("/reset-password")
async def reset_password(token: str, new_password: str):
    if users_collection is None:
        raise HTTPException(status_code=500, detail="Database connection not available")
    
    # Find user with reset token
    user = await users_collection.find_one({"reset_token": token})
    if not user:
        raise HTTPException(status_code=400, detail="Invalid reset token")
    
    # Hash new password
    hashed_password = hash_password(new_password)
    
    # Update password and clear reset token
    await users_collection.update_one(
        {"reset_token": token},
        {
            "$set": {"password": hashed_password, "updated_at": datetime.now()}, 
            "$unset": {"reset_token": "", "reset_token_expires": ""}
        }
    )
    
    return {"message": "Password reset successfully"}

@router.get("/users")
async def get_all_users():
    if users_collection is None:
        raise HTTPException(status_code=500, detail="Database connection not available")
    
    # Get all users from MongoDB
    users_cursor = users_collection.find({})
    users_data = []
    
    async for user in users_cursor:
        # Remove password from response
        user_data = {k: v for k, v in user.items() if k != "password"}
        user_data["id"] = str(user_data["_id"])
        del user_data["_id"]
        users_data.append(user_data)
    
    return {"users": users_data, "total": len(users_data)}
