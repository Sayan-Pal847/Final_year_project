from fastapi import APIRouter

router = APIRouter()

@router.post("/parse")
async def parse_job_description(jd_text: str):
    return {"jd": jd_text, "msg": "Job description parsed"}
