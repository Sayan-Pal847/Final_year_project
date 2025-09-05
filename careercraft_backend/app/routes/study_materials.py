from fastapi import APIRouter

router = APIRouter()

@router.get("/recommend")
async def recommend_study_materials(skill: str):
    return {
        "skill": skill,
        "resources": [
            f"https://example.com/learn/{skill}",
            f"https://youtube.com/results?search_query={skill}"
        ]
    }
