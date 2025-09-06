from fastapi import APIRouter, HTTPException
from typing import List, Optional, Dict
from datetime import datetime
import uuid

router = APIRouter()

# Dummy study materials data for testing
dummy_materials = [
    {
        "id": "material_1",
        "title": "Complete Python Bootcamp",
        "type": "course",
        "category": "programming",
        "skill": "Python",
        "difficulty": "beginner",
        "duration_hours": 40,
        "platform": "Udemy",
        "url": "https://udemy.com/python-bootcamp",
        "rating": 4.7,
        "price": 89.99,
        "description": "Learn Python programming from scratch with hands-on projects",
        "instructor": "Dr. Angela Yu",
        "language": "English",
        "created_date": "2024-01-15T10:30:00Z",
        "tags": ["python", "programming", "beginner", "bootcamp"]
    },
    {
        "id": "material_2",
        "title": "React Documentation",
        "type": "documentation",
        "category": "web_development",
        "skill": "React",
        "difficulty": "intermediate",
        "duration_hours": 20,
        "platform": "Official",
        "url": "https://reactjs.org/docs",
        "rating": 4.9,
        "price": 0,
        "description": "Official React documentation and tutorials",
        "instructor": "React Team",
        "language": "English",
        "created_date": "2024-01-20T14:45:00Z",
        "tags": ["react", "javascript", "frontend", "documentation"]
    },
    {
        "id": "material_3",
        "title": "AWS Solutions Architect Certification",
        "type": "certification",
        "category": "cloud_computing",
        "skill": "AWS",
        "difficulty": "advanced",
        "duration_hours": 80,
        "platform": "AWS Training",
        "url": "https://aws.amazon.com/certification/solutions-architect-associate/",
        "rating": 4.8,
        "price": 150,
        "description": "AWS Certified Solutions Architect Associate certification",
        "instructor": "AWS",
        "language": "English",
        "created_date": "2024-01-25T09:15:00Z",
        "tags": ["aws", "cloud", "certification", "architecture"]
    }
]

# User progress tracking
dummy_progress = [
    {
        "id": "progress_1",
        "user_id": "user_1",
        "material_id": "material_1",
        "status": "in_progress",
        "progress_percentage": 65,
        "started_date": "2024-01-15T10:30:00Z",
        "last_accessed": "2024-01-20T14:30:00Z",
        "completed_sections": ["Introduction", "Variables", "Data Types", "Control Flow"],
        "notes": "Great course, very well structured"
    },
    {
        "id": "progress_2",
        "user_id": "user_1",
        "material_id": "material_2",
        "status": "completed",
        "progress_percentage": 100,
        "started_date": "2024-01-10T09:00:00Z",
        "completed_date": "2024-01-18T16:45:00Z",
        "last_accessed": "2024-01-18T16:45:00Z",
        "completed_sections": ["Getting Started", "Components", "Hooks", "Advanced Topics"],
        "notes": "Excellent documentation, very comprehensive"
    }
]

# User bookmarks
dummy_bookmarks = [
    {
        "id": "bookmark_1",
        "user_id": "user_1",
        "material_id": "material_3",
        "bookmarked_date": "2024-01-25T09:15:00Z",
        "notes": "Want to take this certification next month"
    }
]

@router.get("/recommend")
async def recommend_study_materials(
    skill: str,
    difficulty: Optional[str] = None,
    type: Optional[str] = None,
    limit: int = 10
):
    # Filter materials by skill
    filtered_materials = [m for m in dummy_materials if skill.lower() in m["skill"].lower()]
    
    # Apply additional filters
    if difficulty:
        filtered_materials = [m for m in filtered_materials if m["difficulty"] == difficulty]
    
    if type:
        filtered_materials = [m for m in filtered_materials if m["type"] == type]
    
    # Sort by rating and limit results
    filtered_materials.sort(key=lambda x: x["rating"], reverse=True)
    recommended = filtered_materials[:limit]
    
    return {
        "skill": skill,
        "materials": recommended,
        "total": len(recommended),
        "filters_applied": {
            "difficulty": difficulty,
            "type": type
        }
    }

@router.get("/")
async def get_all_materials(
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    type: Optional[str] = None,
    platform: Optional[str] = None,
    limit: int = 20,
    offset: int = 0
):
    filtered_materials = dummy_materials.copy()
    
    if category:
        filtered_materials = [m for m in filtered_materials if m["category"] == category]
    
    if difficulty:
        filtered_materials = [m for m in filtered_materials if m["difficulty"] == difficulty]
    
    if type:
        filtered_materials = [m for m in filtered_materials if m["type"] == type]
    
    if platform:
        filtered_materials = [m for m in filtered_materials if m["platform"].lower() == platform.lower()]
    
    # Apply pagination
    start = offset
    end = offset + limit
    paginated_materials = filtered_materials[start:end]
    
    return {
        "materials": paginated_materials,
        "total": len(filtered_materials),
        "page": offset // limit + 1,
        "limit": limit
    }

@router.get("/{material_id}")
async def get_material(material_id: str):
    material = next((m for m in dummy_materials if m["id"] == material_id), None)
    if not material:
        raise HTTPException(status_code=404, detail="Study material not found")
    
    return {"material": material}

@router.get("/categories/")
async def get_categories():
    categories = list(set(m["category"] for m in dummy_materials))
    return {"categories": categories}

@router.get("/platforms/")
async def get_platforms():
    platforms = list(set(m["platform"] for m in dummy_materials))
    return {"platforms": platforms}

@router.get("/skills/")
async def get_skills():
    skills = list(set(m["skill"] for m in dummy_materials))
    return {"skills": skills}

@router.post("/progress/start")
async def start_learning(
    material_id: str,
    user_id: str = "user_1"
):
    material = next((m for m in dummy_materials if m["id"] == material_id), None)
    if not material:
        raise HTTPException(status_code=404, detail="Study material not found")
    
    # Check if already started
    existing_progress = next((p for p in dummy_progress if p["user_id"] == user_id and p["material_id"] == material_id), None)
    if existing_progress:
        return {"message": "Already started learning this material", "progress": existing_progress}
    
    # Create new progress record
    progress_id = f"progress_{len(dummy_progress) + 1}"
    new_progress = {
        "id": progress_id,
        "user_id": user_id,
        "material_id": material_id,
        "status": "in_progress",
        "progress_percentage": 0,
        "started_date": datetime.now().isoformat(),
        "last_accessed": datetime.now().isoformat(),
        "completed_sections": [],
        "notes": ""
    }
    
    dummy_progress.append(new_progress)
    return {"message": "Started learning", "progress": new_progress}

@router.put("/progress/{progress_id}")
async def update_progress(
    progress_id: str,
    progress_percentage: int,
    completed_sections: Optional[List[str]] = None,
    notes: Optional[str] = None
):
    progress = next((p for p in dummy_progress if p["id"] == progress_id), None)
    if not progress:
        raise HTTPException(status_code=404, detail="Progress record not found")
    
    progress["progress_percentage"] = min(100, max(0, progress_percentage))
    progress["last_accessed"] = datetime.now().isoformat()
    
    if completed_sections:
        progress["completed_sections"] = completed_sections
    
    if notes:
        progress["notes"] = notes
    
    # Mark as completed if 100%
    if progress["progress_percentage"] == 100:
        progress["status"] = "completed"
        progress["completed_date"] = datetime.now().isoformat()
    
    return {"message": "Progress updated", "progress": progress}

@router.get("/progress/user/{user_id}")
async def get_user_progress(user_id: str, status: Optional[str] = None):
    user_progress = [p for p in dummy_progress if p["user_id"] == user_id]
    
    if status:
        user_progress = [p for p in user_progress if p["status"] == status]
    
    # Add material details to progress
    for progress in user_progress:
        material = next((m for m in dummy_materials if m["id"] == progress["material_id"]), None)
        if material:
            progress["material"] = material
    
    return {"progress": user_progress, "total": len(user_progress)}

@router.post("/bookmark")
async def bookmark_material(
    material_id: str,
    user_id: str = "user_1",
    notes: Optional[str] = None
):
    material = next((m for m in dummy_materials if m["id"] == material_id), None)
    if not material:
        raise HTTPException(status_code=404, detail="Study material not found")
    
    # Check if already bookmarked
    existing_bookmark = next((b for b in dummy_bookmarks if b["user_id"] == user_id and b["material_id"] == material_id), None)
    if existing_bookmark:
        return {"message": "Material already bookmarked", "bookmark": existing_bookmark}
    
    # Create new bookmark
    bookmark_id = f"bookmark_{len(dummy_bookmarks) + 1}"
    new_bookmark = {
        "id": bookmark_id,
        "user_id": user_id,
        "material_id": material_id,
        "bookmarked_date": datetime.now().isoformat(),
        "notes": notes or ""
    }
    
    dummy_bookmarks.append(new_bookmark)
    return {"message": "Material bookmarked", "bookmark": new_bookmark}

@router.get("/bookmarks/{user_id}")
async def get_user_bookmarks(user_id: str):
    user_bookmarks = [b for b in dummy_bookmarks if b["user_id"] == user_id]
    
    # Add material details to bookmarks
    for bookmark in user_bookmarks:
        material = next((m for m in dummy_materials if m["id"] == bookmark["material_id"]), None)
        if material:
            bookmark["material"] = material
    
    return {"bookmarks": user_bookmarks, "total": len(user_bookmarks)}

@router.delete("/bookmark/{bookmark_id}")
async def remove_bookmark(bookmark_id: str):
    global dummy_bookmarks
    bookmark = next((b for b in dummy_bookmarks if b["id"] == bookmark_id), None)
    if not bookmark:
        raise HTTPException(status_code=404, detail="Bookmark not found")
    
    dummy_bookmarks = [b for b in dummy_bookmarks if b["id"] != bookmark_id]
    return {"message": "Bookmark removed successfully"}

@router.get("/search")
async def search_materials(
    query: str,
    category: Optional[str] = None,
    difficulty: Optional[str] = None,
    type: Optional[str] = None,
    limit: int = 10
):
    # Search in title, description, and tags
    search_terms = query.lower().split()
    filtered_materials = []
    
    for material in dummy_materials:
        searchable_text = f"{material['title']} {material['description']} {' '.join(material['tags'])}".lower()
        if any(term in searchable_text for term in search_terms):
            filtered_materials.append(material)
    
    # Apply additional filters
    if category:
        filtered_materials = [m for m in filtered_materials if m["category"] == category]
    
    if difficulty:
        filtered_materials = [m for m in filtered_materials if m["difficulty"] == difficulty]
    
    if type:
        filtered_materials = [m for m in filtered_materials if m["type"] == type]
    
    # Sort by relevance (rating) and limit
    filtered_materials.sort(key=lambda x: x["rating"], reverse=True)
    results = filtered_materials[:limit]
    
    return {
        "query": query,
        "results": results,
        "total": len(results)
    }

@router.get("/trending")
async def get_trending_materials(limit: int = 10):
    # Sort by rating and get top materials
    trending = sorted(dummy_materials, key=lambda x: x["rating"], reverse=True)[:limit]
    
    return {"trending_materials": trending}

@router.get("/recommendations/{user_id}")
async def get_personalized_recommendations(user_id: str, limit: int = 5):
    # Get user's learning history
    user_progress = [p for p in dummy_progress if p["user_id"] == user_id]
    user_skills = set()
    
    for progress in user_progress:
        material = next((m for m in dummy_materials if m["id"] == progress["material_id"]), None)
        if material:
            user_skills.add(material["skill"])
    
    # Recommend materials for skills user hasn't learned yet
    all_skills = set(m["skill"] for m in dummy_materials)
    unlearned_skills = all_skills - user_skills
    
    recommendations = []
    for skill in list(unlearned_skills)[:3]:  # Top 3 unlearned skills
        skill_materials = [m for m in dummy_materials if m["skill"] == skill]
        if skill_materials:
            # Get highest rated material for this skill
            best_material = max(skill_materials, key=lambda x: x["rating"])
            recommendations.append(best_material)
    
    return {
        "user_id": user_id,
        "recommendations": recommendations[:limit],
        "based_on_skills": list(unlearned_skills)
    }
