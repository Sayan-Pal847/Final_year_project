from fastapi import FastAPI
from app.routes import auth, resume, job, cover_letter, interview, gap_analysis, study_materials

app = FastAPI(title="CareerCraft Backend", version="1.0")

# Register routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(resume.router, prefix="/resume", tags=["Resume"])
app.include_router(job.router, prefix="/job", tags=["Job Descriptions"])
app.include_router(cover_letter.router, prefix="/cover-letter", tags=["Cover Letters"])
app.include_router(interview.router, prefix="/interview", tags=["Mock Interview"])
app.include_router(gap_analysis.router, prefix="/gap-analysis", tags=["Gap Analysis"])
app.include_router(study_materials.router, prefix="/study-materials", tags=["Study Materials"])

@app.get("/")
def root():
    return {"message": "CareerCraft Backend is running 🚀"}
