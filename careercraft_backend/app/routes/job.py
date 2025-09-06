from fastapi import APIRouter, HTTPException
from typing import List, Optional
from datetime import datetime
import uuid

router = APIRouter()

# Dummy job data for testing
dummy_jobs = [
    {
        "id": "job_1",
        "title": "Senior Python Developer",
        "company": "Tech Solutions Inc",
        "location": "San Francisco, CA",
        "salary_range": "$120,000 - $150,000",
        "employment_type": "Full-time",
        "posted_date": "2024-01-15T10:30:00Z",
        "description": "We are looking for a Senior Python Developer to join our team...",
        "requirements": [
            "5+ years of Python experience",
            "Experience with FastAPI or Django",
            "Knowledge of MongoDB or PostgreSQL",
            "Strong problem-solving skills"
        ],
        "skills": ["Python", "FastAPI", "MongoDB", "Docker", "AWS"],
        "benefits": [
            "Health insurance",
            "401k matching",
            "Flexible work hours",
            "Remote work options"
        ],
        "parsed_data": {
            "required_skills": ["Python", "FastAPI", "MongoDB", "Docker"],
            "preferred_skills": ["AWS", "React", "JavaScript"],
            "experience_level": "Senior",
            "education_required": "Bachelor's degree"
        }
    },
    {
        "id": "job_2",
        "title": "Full Stack Developer",
        "company": "StartupXYZ",
        "location": "New York, NY",
        "salary_range": "$90,000 - $120,000",
        "employment_type": "Full-time",
        "posted_date": "2024-01-20T14:45:00Z",
        "description": "Join our growing startup as a Full Stack Developer...",
        "requirements": [
            "3+ years of full-stack development",
            "Proficiency in React and Node.js",
            "Database design experience",
            "Agile development experience"
        ],
        "skills": ["React", "Node.js", "JavaScript", "PostgreSQL", "Git"],
        "benefits": [
            "Equity options",
            "Health insurance",
            "Unlimited PTO",
            "Learning budget"
        ],
        "parsed_data": {
            "required_skills": ["React", "Node.js", "JavaScript", "PostgreSQL"],
            "preferred_skills": ["TypeScript", "Docker", "AWS"],
            "experience_level": "Mid-level",
            "education_required": "Bachelor's degree preferred"
        }
    }
]

@router.post("/parse")
async def parse_job_description(jd_text: str):
    # Dummy parsing logic
    parsed_data = {
        "title": "Software Developer",
        "company": "Sample Company",
        "location": "Remote",
        "required_skills": ["Python", "FastAPI", "MongoDB"],
        "preferred_skills": ["Docker", "AWS", "React"],
        "experience_level": "Mid-level",
        "education_required": "Bachelor's degree",
        "salary_mentioned": False,
        "remote_work": True,
        "employment_type": "Full-time"
    }
    
    return {
        "job_id": f"parsed_{uuid.uuid4().hex[:8]}",
        "original_text": jd_text,
        "parsed_data": parsed_data,
        "message": "Job description parsed successfully"
    }

@router.get("/")
async def get_jobs(
    search: Optional[str] = None,
    location: Optional[str] = None,
    skills: Optional[List[str]] = None,
    limit: int = 10,
    offset: int = 0
):
    filtered_jobs = dummy_jobs.copy()
    
    if search:
        filtered_jobs = [job for job in filtered_jobs if search.lower() in job["title"].lower() or search.lower() in job["company"].lower()]
    
    if location:
        filtered_jobs = [job for job in filtered_jobs if location.lower() in job["location"].lower()]
    
    if skills:
        filtered_jobs = [job for job in filtered_jobs if any(skill.lower() in [s.lower() for s in job["skills"]] for skill in skills)]
    
    # Apply pagination
    start = offset
    end = offset + limit
    paginated_jobs = filtered_jobs[start:end]
    
    return {
        "jobs": paginated_jobs,
        "total": len(filtered_jobs),
        "page": offset // limit + 1,
        "limit": limit
    }

@router.get("/{job_id}")
async def get_job(job_id: str):
    job = next((j for j in dummy_jobs if j["id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return {"job": job}

@router.post("/")
async def create_job(
    title: str,
    company: str,
    location: str,
    description: str,
    requirements: List[str],
    skills: List[str],
    salary_range: Optional[str] = None
):
    job_id = f"job_{len(dummy_jobs) + 1}"
    new_job = {
        "id": job_id,
        "title": title,
        "company": company,
        "location": location,
        "salary_range": salary_range,
        "employment_type": "Full-time",
        "posted_date": datetime.now().isoformat(),
        "description": description,
        "requirements": requirements,
        "skills": skills,
        "benefits": [],
        "parsed_data": {
            "required_skills": skills[:3],
            "preferred_skills": skills[3:] if len(skills) > 3 else [],
            "experience_level": "Mid-level",
            "education_required": "Bachelor's degree"
        }
    }
    
    dummy_jobs.append(new_job)
    return {"job": new_job, "message": "Job created successfully"}

@router.put("/{job_id}")
async def update_job(
    job_id: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
    requirements: Optional[List[str]] = None
):
    job = next((j for j in dummy_jobs if j["id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    if title:
        job["title"] = title
    if description:
        job["description"] = description
    if requirements:
        job["requirements"] = requirements
    
    return {"job": job, "message": "Job updated successfully"}

@router.delete("/{job_id}")
async def delete_job(job_id: str):
    global dummy_jobs
    job = next((j for j in dummy_jobs if j["id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    dummy_jobs = [j for j in dummy_jobs if j["id"] != job_id]
    return {"message": "Job deleted successfully"}

@router.post("/match/{job_id}")
async def match_job_with_resume(job_id: str, resume_id: str):
    job = next((j for j in dummy_jobs if j["id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Dummy matching logic
    match_result = {
        "job_id": job_id,
        "resume_id": resume_id,
        "match_score": 85,
        "matched_skills": ["Python", "FastAPI", "MongoDB"],
        "missing_skills": ["Docker", "AWS"],
        "recommendations": [
            "Add Docker experience to your resume",
            "Consider getting AWS certification",
            "Highlight your Python projects"
        ],
        "compatibility": "High",
        "fit_analysis": {
            "technical_fit": 90,
            "experience_fit": 80,
            "education_fit": 85
        }
    }
    
    return match_result

@router.get("/search/skills")
async def search_jobs_by_skills(skills: List[str]):
    matching_jobs = []
    
    for job in dummy_jobs:
        job_skills = [skill.lower() for skill in job["skills"]]
        search_skills = [skill.lower() for skill in skills]
        matches = sum(1 for skill in search_skills if skill in job_skills)
        
        if matches > 0:
            matching_jobs.append({
                **job,
                "skill_matches": matches,
                "match_percentage": (matches / len(search_skills)) * 100
            })
    
    # Sort by match percentage
    matching_jobs.sort(key=lambda x: x["match_percentage"], reverse=True)
    
    return {
        "jobs": matching_jobs,
        "total": len(matching_jobs),
        "searched_skills": skills
    }

@router.post("/save/{job_id}")
async def save_job(job_id: str, user_id: str):
    job = next((j for j in dummy_jobs if j["id"] == job_id), None)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    # Dummy save functionality
    saved_job = {
        "user_id": user_id,
        "job_id": job_id,
        "saved_date": datetime.now().isoformat(),
        "status": "saved"
    }
    
    return {
        "message": "Job saved successfully",
        "saved_job": saved_job
    }

@router.get("/trending/skills")
async def get_trending_skills():
    # Dummy trending skills data
    trending_skills = [
        {"skill": "Python", "demand": 95, "growth": "+15%"},
        {"skill": "React", "demand": 88, "growth": "+12%"},
        {"skill": "AWS", "demand": 82, "growth": "+18%"},
        {"skill": "Docker", "demand": 78, "growth": "+20%"},
        {"skill": "Kubernetes", "demand": 75, "growth": "+25%"}
    ]
    
    return {"trending_skills": trending_skills}

@router.get("/companies")
async def get_companies():
    companies = list(set(job["company"] for job in dummy_jobs))
    return {"companies": companies, "total": len(companies)}
