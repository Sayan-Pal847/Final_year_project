from fastapi import APIRouter, HTTPException
from typing import List, Optional
from datetime import datetime
import uuid

router = APIRouter()

# Dummy cover letter data for testing
dummy_cover_letters = [
    {
        "id": "cl_1",
        "user_id": "user_1",
        "job_title": "Senior Python Developer",
        "company": "Tech Solutions Inc",
        "candidate_name": "John Doe",
        "content": "Dear Hiring Manager,\n\nI am writing to express my strong interest in the Senior Python Developer position at Tech Solutions Inc. With over 5 years of experience in Python development and a passion for creating scalable web applications, I am confident that I would be a valuable addition to your team.\n\nIn my current role, I have developed and maintained several web applications using Python, FastAPI, and MongoDB. I have experience with cloud technologies and have successfully deployed applications on AWS. My strong problem-solving skills and attention to detail have helped me deliver high-quality solutions that meet business requirements.\n\nI am particularly drawn to this position because of the opportunity to work with cutting-edge technologies and contribute to innovative projects. I am excited about the possibility of bringing my technical expertise and collaborative spirit to your team.\n\nThank you for considering my application. I look forward to discussing how my skills and experience can contribute to your company's success.\n\nSincerely,\nJohn Doe",
        "created_date": "2024-01-15T10:30:00Z",
        "last_modified": "2024-01-15T10:30:00Z",
        "status": "draft",
        "tone": "professional",
        "length": "medium"
    },
    {
        "id": "cl_2",
        "user_id": "user_2",
        "job_title": "Full Stack Developer",
        "company": "StartupXYZ",
        "candidate_name": "Jane Smith",
        "content": "Dear StartupXYZ Team,\n\nI am excited to apply for the Full Stack Developer position at StartupXYZ. As a passionate developer with experience in both frontend and backend technologies, I am eager to contribute to your innovative projects and growing team.\n\nMy background includes developing responsive web applications using React and Node.js, with experience in database design and API development. I have worked in agile environments and am comfortable with rapid iteration and collaborative development processes.\n\nWhat excites me most about this opportunity is the chance to work in a dynamic startup environment where I can make a real impact. I am particularly interested in the technical challenges and growth opportunities that come with being part of a fast-growing company.\n\nI would welcome the opportunity to discuss how my skills and enthusiasm can contribute to StartupXYZ's continued success.\n\nBest regards,\nJane Smith",
        "created_date": "2024-01-20T14:45:00Z",
        "last_modified": "2024-01-20T14:45:00Z",
        "status": "final",
        "tone": "enthusiastic",
        "length": "short"
    }
]

# Cover letter templates
cover_letter_templates = [
    {
        "id": "template_1",
        "name": "Professional Template",
        "description": "A formal, professional cover letter template",
        "sections": [
            "Header with contact information",
            "Professional greeting",
            "Opening paragraph with position interest",
            "Body paragraphs highlighting relevant experience",
            "Closing paragraph with call to action",
            "Professional sign-off"
        ],
        "tone": "professional",
        "length": "medium"
    },
    {
        "id": "template_2",
        "name": "Creative Template",
        "description": "A more creative and engaging cover letter template",
        "sections": [
            "Creative header",
            "Personal greeting",
            "Hook opening paragraph",
            "Story-driven experience section",
            "Enthusiastic closing",
            "Personal sign-off"
        ],
        "tone": "creative",
        "length": "long"
    },
    {
        "id": "template_3",
        "name": "Concise Template",
        "description": "A brief and to-the-point cover letter template",
        "sections": [
            "Simple header",
            "Direct greeting",
            "Brief interest statement",
            "Key qualifications",
            "Quick closing",
            "Simple sign-off"
        ],
        "tone": "direct",
        "length": "short"
    }
]

@router.post("/generate")
async def generate_cover_letter(
    job_title: str,
    candidate_name: str,
    company: str = "Company Name",
    user_id: str = "user_1",
    template_id: str = "template_1",
    tone: str = "professional"
):
    # Generate dummy cover letter content
    cover_letter_content = f"""Dear Hiring Manager,

I am writing to express my strong interest in the {job_title} position at {company}. With my relevant experience and passion for this field, I am confident that I would be a valuable addition to your team.

In my professional experience, I have developed strong skills that align well with the requirements for this role. I am particularly drawn to this opportunity because of the chance to contribute to meaningful projects and work with a talented team.

I would welcome the opportunity to discuss how my skills and experience can contribute to {company}'s continued success.

Sincerely,
{candidate_name}"""

    cover_letter_id = f"cl_{len(dummy_cover_letters) + 1}"
    new_cover_letter = {
        "id": cover_letter_id,
        "user_id": user_id,
        "job_title": job_title,
        "company": company,
        "candidate_name": candidate_name,
        "content": cover_letter_content,
        "created_date": datetime.now().isoformat(),
        "last_modified": datetime.now().isoformat(),
        "status": "draft",
        "tone": tone,
        "length": "medium",
        "template_id": template_id
    }
    
    dummy_cover_letters.append(new_cover_letter)
    
    return {
        "cover_letter_id": cover_letter_id,
        "job_title": job_title,
        "candidate": candidate_name,
        "company": company,
        "cover_letter": cover_letter_content,
        "template_used": template_id
    }

@router.get("/")
async def get_cover_letters(user_id: str, status: Optional[str] = None):
    user_letters = [cl for cl in dummy_cover_letters if cl["user_id"] == user_id]
    
    if status:
        user_letters = [cl for cl in user_letters if cl["status"] == status]
    
    return {
        "cover_letters": user_letters,
        "total": len(user_letters)
    }

@router.get("/{cover_letter_id}")
async def get_cover_letter(cover_letter_id: str):
    cover_letter = next((cl for cl in dummy_cover_letters if cl["id"] == cover_letter_id), None)
    if not cover_letter:
        raise HTTPException(status_code=404, detail="Cover letter not found")
    
    return {"cover_letter": cover_letter}

@router.put("/{cover_letter_id}")
async def update_cover_letter(
    cover_letter_id: str,
    content: Optional[str] = None,
    tone: Optional[str] = None,
    status: Optional[str] = None
):
    cover_letter = next((cl for cl in dummy_cover_letters if cl["id"] == cover_letter_id), None)
    if not cover_letter:
        raise HTTPException(status_code=404, detail="Cover letter not found")
    
    if content:
        cover_letter["content"] = content
    if tone:
        cover_letter["tone"] = tone
    if status:
        cover_letter["status"] = status
    
    cover_letter["last_modified"] = datetime.now().isoformat()
    
    return {"cover_letter": cover_letter, "message": "Cover letter updated successfully"}

@router.delete("/{cover_letter_id}")
async def delete_cover_letter(cover_letter_id: str):
    global dummy_cover_letters
    cover_letter = next((cl for cl in dummy_cover_letters if cl["id"] == cover_letter_id), None)
    if not cover_letter:
        raise HTTPException(status_code=404, detail="Cover letter not found")
    
    dummy_cover_letters = [cl for cl in dummy_cover_letters if cl["id"] != cover_letter_id]
    return {"message": "Cover letter deleted successfully"}

@router.get("/templates/")
async def get_templates():
    return {"templates": cover_letter_templates}

@router.get("/templates/{template_id}")
async def get_template(template_id: str):
    template = next((t for t in cover_letter_templates if t["id"] == template_id), None)
    if not template:
        raise HTTPException(status_code=404, detail="Template not found")
    
    return {"template": template}

@router.post("/customize/{cover_letter_id}")
async def customize_cover_letter(
    cover_letter_id: str,
    customizations: dict
):
    cover_letter = next((cl for cl in dummy_cover_letters if cl["id"] == cover_letter_id), None)
    if not cover_letter:
        raise HTTPException(status_code=404, detail="Cover letter not found")
    
    # Apply customizations
    for key, value in customizations.items():
        if key in cover_letter:
            cover_letter[key] = value
    
    cover_letter["last_modified"] = datetime.now().isoformat()
    
    return {
        "cover_letter": cover_letter,
        "message": "Cover letter customized successfully"
    }

@router.post("/analyze/{cover_letter_id}")
async def analyze_cover_letter(cover_letter_id: str):
    cover_letter = next((cl for cl in dummy_cover_letters if cl["id"] == cover_letter_id), None)
    if not cover_letter:
        raise HTTPException(status_code=404, detail="Cover letter not found")
    
    # Dummy analysis
    analysis = {
        "cover_letter_id": cover_letter_id,
        "word_count": len(cover_letter["content"].split()),
        "readability_score": 75,
        "tone_analysis": {
            "professional": 85,
            "enthusiastic": 70,
            "confident": 80
        },
        "strengths": [
            "Clear structure",
            "Relevant experience mentioned",
            "Professional tone"
        ],
        "improvements": [
            "Add more specific achievements",
            "Include quantifiable results",
            "Personalize the opening"
        ],
        "keywords_used": ["experience", "skills", "opportunity", "contribute"],
        "missing_keywords": ["achievements", "results", "impact"],
        "overall_score": 78
    }
    
    return {"analysis": analysis}

@router.post("/duplicate/{cover_letter_id}")
async def duplicate_cover_letter(cover_letter_id: str, new_job_title: str = None):
    original = next((cl for cl in dummy_cover_letters if cl["id"] == cover_letter_id), None)
    if not original:
        raise HTTPException(status_code=404, detail="Cover letter not found")
    
    new_id = f"cl_{len(dummy_cover_letters) + 1}"
    duplicate = original.copy()
    duplicate["id"] = new_id
    duplicate["job_title"] = new_job_title or original["job_title"]
    duplicate["created_date"] = datetime.now().isoformat()
    duplicate["last_modified"] = datetime.now().isoformat()
    duplicate["status"] = "draft"
    
    dummy_cover_letters.append(duplicate)
    
    return {
        "new_cover_letter": duplicate,
        "message": "Cover letter duplicated successfully"
    }

@router.get("/history/{user_id}")
async def get_cover_letter_history(user_id: str, limit: int = 10):
    user_letters = [cl for cl in dummy_cover_letters if cl["user_id"] == user_id]
    user_letters.sort(key=lambda x: x["last_modified"], reverse=True)
    
    return {
        "cover_letters": user_letters[:limit],
        "total": len(user_letters)
    }
