from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List, Optional
import uuid
from datetime import datetime

router = APIRouter()

# Dummy resume data for testing
dummy_resumes = [
    {
        "id": "resume_1",
        "user_id": "user_1",
        "filename": "john_doe_resume.pdf",
        "upload_date": "2024-01-15T10:30:00Z",
        "parsed_data": {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "phone": "+1234567890",
            "skills": ["Python", "FastAPI", "MongoDB", "React", "JavaScript"],
            "experience": [
                {
                    "company": "Tech Corp",
                    "position": "Software Developer",
                    "duration": "2 years",
                    "description": "Developed web applications using Python and FastAPI"
                }
            ],
            "education": [
                {
                    "degree": "Bachelor of Computer Science",
                    "university": "University of Technology",
                    "year": "2022"
                }
            ],
            "summary": "Experienced software developer with expertise in Python and web technologies"
        },
        "analysis": {
            "strengths": ["Strong technical skills", "Good project experience"],
            "weaknesses": ["Limited leadership experience", "No cloud certifications"],
            "score": 85
        }
    },
    {
        "id": "resume_2",
        "user_id": "user_2",
        "filename": "jane_smith_resume.pdf",
        "upload_date": "2024-01-20T14:45:00Z",
        "parsed_data": {
            "name": "Jane Smith",
            "email": "jane.smith@example.com",
            "phone": "+1987654321",
            "skills": ["Java", "Spring Boot", "MySQL", "Angular", "Docker"],
            "experience": [
                {
                    "company": "Data Solutions Inc",
                    "position": "Backend Developer",
                    "duration": "1.5 years",
                    "description": "Built scalable backend services using Java and Spring Boot"
                }
            ],
            "education": [
                {
                    "degree": "Master of Software Engineering",
                    "university": "Tech Institute",
                    "year": "2023"
                }
            ],
            "summary": "Backend developer specializing in Java and microservices architecture"
        },
        "analysis": {
            "strengths": ["Advanced degree", "Modern tech stack"],
            "weaknesses": ["Less industry experience", "No DevOps knowledge"],
            "score": 78
        }
    }
]

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...), user_id: str = "user_1"):
    # Dummy implementation
    resume_id = f"resume_{len(dummy_resumes) + 1}"
    new_resume = {
        "id": resume_id,
        "user_id": user_id,
        "filename": file.filename,
        "upload_date": datetime.now().isoformat(),
        "parsed_data": None,
        "analysis": None
    }
    dummy_resumes.append(new_resume)
    
    return {
        "resume_id": resume_id,
        "filename": file.filename,
        "message": "Resume uploaded successfully",
        "status": "pending_parsing"
    }

@router.get("/parse/{resume_id}")
async def parse_resume(resume_id: str):
    resume = next((r for r in dummy_resumes if r["id"] == resume_id), None)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    # Dummy parsing result
    parsed_data = {
        "name": "Sample User",
        "email": "user@example.com",
        "phone": "+1234567890",
        "skills": ["Python", "FastAPI", "MongoDB", "React", "JavaScript", "Docker"],
        "experience": [
            {
                "company": "Sample Company",
                "position": "Software Developer",
                "duration": "2 years",
                "description": "Developed web applications and APIs"
            }
        ],
        "education": [
            {
                "degree": "Bachelor of Computer Science",
                "university": "University Name",
                "year": "2022"
            }
        ],
        "summary": "Experienced software developer with strong technical skills"
    }
    
    resume["parsed_data"] = parsed_data
    return {"resume_id": resume_id, "parsed_data": parsed_data}

@router.get("/{resume_id}")
async def get_resume(resume_id: str):
    resume = next((r for r in dummy_resumes if r["id"] == resume_id), None)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    return {"resume": resume}

@router.get("/user/{user_id}")
async def get_user_resumes(user_id: str):
    user_resumes = [r for r in dummy_resumes if r["user_id"] == user_id]
    return {"resumes": user_resumes, "total": len(user_resumes)}

@router.put("/{resume_id}")
async def update_resume(resume_id: str, name: Optional[str] = None, skills: Optional[List[str]] = None):
    resume = next((r for r in dummy_resumes if r["id"] == resume_id), None)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    if name and resume["parsed_data"]:
        resume["parsed_data"]["name"] = name
    if skills and resume["parsed_data"]:
        resume["parsed_data"]["skills"] = skills
    
    return {"message": "Resume updated successfully", "resume": resume}

@router.delete("/{resume_id}")
async def delete_resume(resume_id: str):
    global dummy_resumes
    resume = next((r for r in dummy_resumes if r["id"] == resume_id), None)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    dummy_resumes = [r for r in dummy_resumes if r["id"] != resume_id]
    return {"message": "Resume deleted successfully"}

@router.post("/analyze/{resume_id}")
async def analyze_resume(resume_id: str):
    resume = next((r for r in dummy_resumes if r["id"] == resume_id), None)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    # Dummy analysis
    analysis = {
        "strengths": [
            "Strong technical skills in modern technologies",
            "Good project experience",
            "Relevant education background"
        ],
        "weaknesses": [
            "Limited leadership experience",
            "No cloud certifications",
            "Could improve soft skills"
        ],
        "recommendations": [
            "Consider getting AWS certification",
            "Take on more leadership roles",
            "Improve communication skills"
        ],
        "score": 82,
        "areas_for_improvement": [
            "Cloud technologies",
            "Leadership skills",
            "Project management"
        ]
    }
    
    resume["analysis"] = analysis
    return {"resume_id": resume_id, "analysis": analysis}

@router.get("/skills/extract")
async def extract_skills_from_text(text: str):
    # Dummy skill extraction
    common_skills = ["Python", "Java", "JavaScript", "React", "Node.js", "MongoDB", "PostgreSQL", "Docker", "AWS", "Git"]
    found_skills = [skill for skill in common_skills if skill.lower() in text.lower()]
    
    return {
        "extracted_skills": found_skills,
        "confidence_scores": {skill: 0.9 for skill in found_skills},
        "suggested_skills": [skill for skill in common_skills if skill not in found_skills][:5]
    }

@router.post("/optimize/{resume_id}")
async def optimize_resume(resume_id: str, target_job: str):
    resume = next((r for r in dummy_resumes if r["id"] == resume_id), None)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    # Dummy optimization suggestions
    optimization_suggestions = {
        "target_job": target_job,
        "suggestions": [
            "Add more relevant keywords from the job description",
            "Quantify your achievements with specific numbers",
            "Reorder skills to match job requirements",
            "Add a professional summary tailored to this role"
        ],
        "keyword_matches": 15,
        "optimization_score": 75
    }
    
    return {"resume_id": resume_id, "optimization": optimization_suggestions}
