from fastapi import APIRouter, HTTPException
from typing import List, Optional, Dict
from datetime import datetime
import uuid

router = APIRouter()

# Dummy gap analysis data for testing
dummy_analyses = [
    {
        "id": "gap_1",
        "user_id": "user_1",
        "resume_id": "resume_1",
        "job_id": "job_1",
        "created_date": "2024-01-15T10:30:00Z",
        "resume_skills": ["Python", "FastAPI", "MongoDB", "React", "JavaScript"],
        "job_skills": ["Python", "FastAPI", "MongoDB", "Docker", "AWS", "Kubernetes"],
        "missing_skills": ["Docker", "AWS", "Kubernetes"],
        "matching_skills": ["Python", "FastAPI", "MongoDB"],
        "match_percentage": 50.0,
        "priority_skills": ["Docker", "AWS"],
        "learning_path": [
            {
                "skill": "Docker",
                "priority": "high",
                "estimated_time": "2-3 weeks",
                "resources": ["Docker Official Tutorial", "Docker for Developers Course"]
            },
            {
                "skill": "AWS",
                "priority": "high", 
                "estimated_time": "4-6 weeks",
                "resources": ["AWS Free Tier", "AWS Certified Solutions Architect Course"]
            }
        ],
        "recommendations": [
            "Focus on containerization with Docker",
            "Get AWS certification for cloud skills",
            "Learn Kubernetes for orchestration"
        ]
    },
    {
        "id": "gap_2",
        "user_id": "user_2",
        "resume_id": "resume_2",
        "job_id": "job_2",
        "created_date": "2024-01-20T14:45:00Z",
        "resume_skills": ["Java", "Spring Boot", "MySQL", "Angular", "Docker"],
        "job_skills": ["React", "Node.js", "JavaScript", "PostgreSQL", "Git"],
        "missing_skills": ["React", "Node.js", "PostgreSQL"],
        "matching_skills": ["JavaScript", "Docker"],
        "match_percentage": 40.0,
        "priority_skills": ["React", "Node.js"],
        "learning_path": [
            {
                "skill": "React",
                "priority": "high",
                "estimated_time": "3-4 weeks",
                "resources": ["React Official Tutorial", "React for Beginners Course"]
            },
            {
                "skill": "Node.js",
                "priority": "high",
                "estimated_time": "4-5 weeks", 
                "resources": ["Node.js Documentation", "Node.js Complete Guide"]
            }
        ],
        "recommendations": [
            "Learn React for frontend development",
            "Master Node.js for backend development",
            "Consider PostgreSQL for database skills"
        ]
    }
]

@router.post("/analyze")
async def analyze_gap(
    resume_skills: List[str],
    job_skills: List[str],
    user_id: str = "user_1",
    resume_id: Optional[str] = None,
    job_id: Optional[str] = None
):
    # Calculate missing skills
    missing_skills = [skill for skill in job_skills if skill not in resume_skills]
    matching_skills = [skill for skill in job_skills if skill in resume_skills]
    
    # Calculate match percentage
    match_percentage = (len(matching_skills) / len(job_skills)) * 100 if job_skills else 0
    
    # Determine priority skills (missing skills that are most important)
    priority_skills = missing_skills[:3]  # Top 3 missing skills as priority
    
    # Generate learning path
    learning_path = []
    for skill in priority_skills:
        learning_path.append({
            "skill": skill,
            "priority": "high" if skill in priority_skills[:2] else "medium",
            "estimated_time": "2-4 weeks",
            "resources": [
                f"{skill} Official Documentation",
                f"Learn {skill} - Online Course",
                f"{skill} Best Practices Guide"
            ]
        })
    
    # Generate recommendations
    recommendations = [
        f"Focus on learning {priority_skills[0] if priority_skills else 'new technologies'}",
        "Practice with real projects to build experience",
        "Consider getting certifications in your target skills"
    ]
    
    # Create analysis record
    analysis_id = f"gap_{len(dummy_analyses) + 1}"
    analysis = {
        "id": analysis_id,
        "user_id": user_id,
        "resume_id": resume_id,
        "job_id": job_id,
        "created_date": datetime.now().isoformat(),
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "missing_skills": missing_skills,
        "matching_skills": matching_skills,
        "match_percentage": round(match_percentage, 2),
        "priority_skills": priority_skills,
        "learning_path": learning_path,
        "recommendations": recommendations
    }
    
    dummy_analyses.append(analysis)
    
    return {
        "analysis_id": analysis_id,
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "missing_skills": missing_skills,
        "matching_skills": matching_skills,
        "match_percentage": round(match_percentage, 2),
        "priority_skills": priority_skills,
        "learning_path": learning_path,
        "recommendations": recommendations
    }

@router.get("/{analysis_id}")
async def get_gap_analysis(analysis_id: str):
    analysis = next((a for a in dummy_analyses if a["id"] == analysis_id), None)
    if not analysis:
        raise HTTPException(status_code=404, detail="Gap analysis not found")
    
    return {"analysis": analysis}

@router.get("/user/{user_id}")
async def get_user_analyses(user_id: str, limit: int = 10):
    user_analyses = [a for a in dummy_analyses if a["user_id"] == user_id]
    user_analyses.sort(key=lambda x: x["created_date"], reverse=True)
    
    return {
        "analyses": user_analyses[:limit],
        "total": len(user_analyses)
    }

@router.post("/detailed/{analysis_id}")
async def get_detailed_analysis(analysis_id: str):
    analysis = next((a for a in dummy_analyses if a["id"] == analysis_id), None)
    if not analysis:
        raise HTTPException(status_code=404, detail="Gap analysis not found")
    
    # Generate detailed analysis
    detailed_analysis = {
        **analysis,
        "detailed_breakdown": {
            "technical_skills": {
                "match_percentage": analysis["match_percentage"],
                "strong_areas": analysis["matching_skills"],
                "weak_areas": analysis["missing_skills"]
            },
            "skill_categories": {
                "programming_languages": {
                    "resume": [s for s in analysis["resume_skills"] if s in ["Python", "Java", "JavaScript", "TypeScript"]],
                    "job": [s for s in analysis["job_skills"] if s in ["Python", "Java", "JavaScript", "TypeScript"]],
                    "gap": [s for s in analysis["missing_skills"] if s in ["Python", "Java", "JavaScript", "TypeScript"]]
                },
                "frameworks": {
                    "resume": [s for s in analysis["resume_skills"] if s in ["React", "Angular", "Vue", "FastAPI", "Django", "Spring Boot"]],
                    "job": [s for s in analysis["job_skills"] if s in ["React", "Angular", "Vue", "FastAPI", "Django", "Spring Boot"]],
                    "gap": [s for s in analysis["missing_skills"] if s in ["React", "Angular", "Vue", "FastAPI", "Django", "Spring Boot"]]
                },
                "databases": {
                    "resume": [s for s in analysis["resume_skills"] if s in ["MongoDB", "PostgreSQL", "MySQL", "Redis"]],
                    "job": [s for s in analysis["job_skills"] if s in ["MongoDB", "PostgreSQL", "MySQL", "Redis"]],
                    "gap": [s for s in analysis["missing_skills"] if s in ["MongoDB", "PostgreSQL", "MySQL", "Redis"]]
                },
                "cloud_technologies": {
                    "resume": [s for s in analysis["resume_skills"] if s in ["AWS", "Azure", "GCP", "Docker", "Kubernetes"]],
                    "job": [s for s in analysis["job_skills"] if s in ["AWS", "Azure", "GCP", "Docker", "Kubernetes"]],
                    "gap": [s for s in analysis["missing_skills"] if s in ["AWS", "Azure", "GCP", "Docker", "Kubernetes"]]
                }
            }
        },
        "improvement_timeline": {
            "immediate": analysis["priority_skills"][:2],
            "short_term": analysis["priority_skills"][2:4] if len(analysis["priority_skills"]) > 2 else [],
            "long_term": analysis["missing_skills"][4:] if len(analysis["missing_skills"]) > 4 else []
        },
        "market_demand": {
            "high_demand": ["Python", "React", "AWS", "Docker"],
            "growing_demand": ["Kubernetes", "TypeScript", "GraphQL"],
            "stable_demand": ["Java", "JavaScript", "SQL"]
        }
    }
    
    return {"detailed_analysis": detailed_analysis}

@router.post("/recommendations/{analysis_id}")
async def get_skill_recommendations(analysis_id: str):
    analysis = next((a for a in dummy_analyses if a["id"] == analysis_id), None)
    if not analysis:
        raise HTTPException(status_code=404, detail="Gap analysis not found")
    
    # Generate skill recommendations
    recommendations = {
        "analysis_id": analysis_id,
        "skill_recommendations": [],
        "learning_resources": [],
        "certification_paths": [],
        "project_suggestions": []
    }
    
    for skill in analysis["priority_skills"]:
        recommendations["skill_recommendations"].append({
            "skill": skill,
            "priority": "high",
            "reason": f"Required for target job but missing from resume",
            "learning_time": "2-4 weeks",
            "difficulty": "intermediate"
        })
    
    # Learning resources
    recommendations["learning_resources"] = [
        {
            "type": "online_course",
            "title": "Complete Web Development Bootcamp",
            "platform": "Udemy",
            "skills_covered": analysis["priority_skills"][:3],
            "duration": "40 hours"
        },
        {
            "type": "documentation",
            "title": "Official Documentation",
            "platform": "Official",
            "skills_covered": analysis["priority_skills"],
            "duration": "Self-paced"
        }
    ]
    
    # Certification paths
    recommendations["certification_paths"] = [
        {
            "certification": "AWS Certified Solutions Architect",
            "skills_covered": ["AWS", "Cloud Architecture"],
            "duration": "3-6 months",
            "cost": "$150"
        },
        {
            "certification": "Docker Certified Associate",
            "skills_covered": ["Docker", "Containerization"],
            "duration": "1-2 months",
            "cost": "$195"
        }
    ]
    
    # Project suggestions
    recommendations["project_suggestions"] = [
        {
            "title": "Full-Stack Web Application",
            "description": "Build a complete web app using your target skills",
            "skills_practiced": analysis["priority_skills"],
            "estimated_time": "2-4 weeks"
        },
        {
            "title": "Microservices Architecture",
            "description": "Design and implement a microservices system",
            "skills_practiced": ["Docker", "AWS", "API Design"],
            "estimated_time": "3-5 weeks"
        }
    ]
    
    return {"recommendations": recommendations}

@router.get("/skills/trending")
async def get_skill_trends():
    # Dummy skill trends data
    trends = {
        "rising_skills": [
            {"skill": "Kubernetes", "growth": "+45%", "demand": "high"},
            {"skill": "GraphQL", "growth": "+38%", "demand": "medium"},
            {"skill": "TypeScript", "growth": "+32%", "demand": "high"},
            {"skill": "Rust", "growth": "+28%", "demand": "medium"}
        ],
        "stable_skills": [
            {"skill": "Python", "growth": "+5%", "demand": "very_high"},
            {"skill": "JavaScript", "growth": "+3%", "demand": "very_high"},
            {"skill": "React", "growth": "+8%", "demand": "high"},
            {"skill": "AWS", "growth": "+12%", "demand": "high"}
        ],
        "declining_skills": [
            {"skill": "jQuery", "growth": "-15%", "demand": "low"},
            {"skill": "PHP", "growth": "-8%", "demand": "medium"},
            {"skill": "AngularJS", "growth": "-25%", "demand": "low"}
        ]
    }
    
    return {"skill_trends": trends}

@router.post("/compare")
async def compare_skills(
    skills_set_1: List[str],
    skills_set_2: List[str],
    comparison_type: str = "overlap"
):
    if comparison_type == "overlap":
        common_skills = [skill for skill in skills_set_1 if skill in skills_set_2]
        unique_to_set_1 = [skill for skill in skills_set_1 if skill not in skills_set_2]
        unique_to_set_2 = [skill for skill in skills_set_2 if skill not in skills_set_1]
        
        return {
            "common_skills": common_skills,
            "unique_to_set_1": unique_to_set_1,
            "unique_to_set_2": unique_to_set_2,
            "overlap_percentage": (len(common_skills) / max(len(skills_set_1), len(skills_set_2))) * 100
        }
    
    return {"message": "Comparison completed"}

@router.delete("/{analysis_id}")
async def delete_analysis(analysis_id: str):
    global dummy_analyses
    analysis = next((a for a in dummy_analyses if a["id"] == analysis_id), None)
    if not analysis:
        raise HTTPException(status_code=404, detail="Gap analysis not found")
    
    dummy_analyses = [a for a in dummy_analyses if a["id"] != analysis_id]
    return {"message": "Gap analysis deleted successfully"}
