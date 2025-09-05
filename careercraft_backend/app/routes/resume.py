from fastapi import APIRouter, UploadFile, File

router = APIRouter()

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    return {"filename": file.filename, "msg": "Resume uploaded successfully"}

@router.get("/parse")
async def parse_resume():
    return {"skills": ["Python", "FastAPI"], "experience": "2 years"}
