from fastapi import APIRouter

router = APIRouter()

@router.post("/generate")
async def generate_cover_letter(job_title: str, candidate_name: str):
    return {
        "job_title": job_title,
        "candidate": candidate_name,
        "cover_letter": "This is a placeholder cover letter."
    }
