from fastapi import APIRouter

router = APIRouter()

@router.post("/analyze")
async def analyze_gap(resume_skills: list[str], job_skills: list[str]):
    missing = [skill for skill in job_skills if skill not in resume_skills]
    return {"resume_skills": resume_skills, "job_skills": job_skills, "missing": missing}
