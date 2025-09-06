from fastapi import APIRouter, HTTPException
from typing import List, Optional
from datetime import datetime
import uuid

router = APIRouter()

# Dummy interview data for testing
dummy_interviews = [
    {
        "id": "interview_1",
        "user_id": "user_1",
        "title": "Python Developer Interview",
        "category": "technical",
        "difficulty": "intermediate",
        "created_date": "2024-01-15T10:30:00Z",
        "status": "completed",
        "questions": [
            {
                "id": "q1",
                "question": "Tell me about yourself and your experience with Python.",
                "answer": "I am a software developer with 5 years of experience in Python development...",
                "feedback": "Good introduction. Consider mentioning specific projects and achievements.",
                "score": 8
            },
            {
                "id": "q2",
                "question": "Explain the difference between lists and tuples in Python.",
                "answer": "Lists are mutable while tuples are immutable...",
                "feedback": "Excellent technical explanation with good examples.",
                "score": 9
            }
        ],
        "overall_score": 85,
        "duration_minutes": 45
    },
    {
        "id": "interview_2",
        "user_id": "user_2",
        "title": "System Design Interview",
        "category": "system_design",
        "difficulty": "advanced",
        "created_date": "2024-01-20T14:45:00Z",
        "status": "in_progress",
        "questions": [
            {
                "id": "q1",
                "question": "Design a URL shortener like bit.ly",
                "answer": "I would start by identifying the core requirements...",
                "feedback": "Good approach. Consider scalability and database design.",
                "score": 7
            }
        ],
        "overall_score": None,
        "duration_minutes": 20
    }
]

# Interview question bank
question_bank = {
    "technical": [
        {
            "id": "tech_1",
            "question": "Tell me about yourself and your technical background.",
            "category": "introduction",
            "difficulty": "easy",
            "expected_keywords": ["experience", "skills", "projects", "technologies"]
        },
        {
            "id": "tech_2",
            "question": "Explain the difference between Python lists and tuples.",
            "category": "python_basics",
            "difficulty": "easy",
            "expected_keywords": ["mutable", "immutable", "performance", "use_cases"]
        },
        {
            "id": "tech_3",
            "question": "How would you optimize a slow database query?",
            "category": "database",
            "difficulty": "intermediate",
            "expected_keywords": ["indexing", "query_optimization", "profiling", "caching"]
        },
        {
            "id": "tech_4",
            "question": "Design a RESTful API for a blog system.",
            "category": "api_design",
            "difficulty": "intermediate",
            "expected_keywords": ["REST", "HTTP_methods", "endpoints", "status_codes"]
        }
    ],
    "behavioral": [
        {
            "id": "behav_1",
            "question": "Tell me about a challenging project you worked on.",
            "category": "project_experience",
            "difficulty": "easy",
            "expected_keywords": ["challenge", "solution", "learning", "outcome"]
        },
        {
            "id": "behav_2",
            "question": "How do you handle conflicts with team members?",
            "category": "teamwork",
            "difficulty": "intermediate",
            "expected_keywords": ["communication", "collaboration", "resolution", "understanding"]
        },
        {
            "id": "behav_3",
            "question": "Describe a time when you had to learn a new technology quickly.",
            "category": "learning_ability",
            "difficulty": "intermediate",
            "expected_keywords": ["learning", "adaptability", "resources", "application"]
        }
    ],
    "system_design": [
        {
            "id": "sys_1",
            "question": "Design a URL shortener service like bit.ly",
            "category": "web_services",
            "difficulty": "advanced",
            "expected_keywords": ["scalability", "database", "caching", "load_balancing"]
        },
        {
            "id": "sys_2",
            "question": "How would you design a chat application?",
            "category": "real_time",
            "difficulty": "advanced",
            "expected_keywords": ["websockets", "message_queue", "scalability", "reliability"]
        }
    ]
}

@router.get("/question")
async def get_interview_question(
    category: str = "technical",
    difficulty: str = "intermediate",
    user_id: str = "user_1"
):
    if category not in question_bank:
        raise HTTPException(status_code=400, detail="Invalid category")
    
    questions = question_bank[category]
    filtered_questions = [q for q in questions if q["difficulty"] == difficulty]
    
    if not filtered_questions:
        # Fallback to any difficulty if none found
        filtered_questions = questions
    
    import random
    selected_question = random.choice(filtered_questions)
    
    return {
        "question_id": selected_question["id"],
        "question": selected_question["question"],
        "category": selected_question["category"],
        "difficulty": selected_question["difficulty"],
        "expected_keywords": selected_question["expected_keywords"]
    }

@router.post("/answer")
async def submit_interview_answer(
    question_id: str,
    answer: str,
    user_id: str = "user_1",
    interview_id: Optional[str] = None
):
    # Find the question to get expected keywords
    question = None
    for category_questions in question_bank.values():
        for q in category_questions:
            if q["id"] == question_id:
                question = q
                break
        if question:
            break
    
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    # Dummy feedback generation
    feedback = generate_feedback(answer, question["expected_keywords"])
    score = calculate_score(answer, question["expected_keywords"])
    
    response = {
        "question_id": question_id,
        "answer": answer,
        "feedback": feedback,
        "score": score,
        "keywords_found": [kw for kw in question["expected_keywords"] if kw.lower() in answer.lower()],
        "missing_keywords": [kw for kw in question["expected_keywords"] if kw.lower() not in answer.lower()]
    }
    
    # If interview_id provided, save to interview
    if interview_id:
        interview = next((i for i in dummy_interviews if i["id"] == interview_id), None)
        if interview:
            # Check if question already exists in interview
            existing_q = next((q for q in interview["questions"] if q["id"] == question_id), None)
            if existing_q:
                existing_q["answer"] = answer
                existing_q["feedback"] = feedback
                existing_q["score"] = score
            else:
                interview["questions"].append({
                    "id": question_id,
                    "question": question["question"],
                    "answer": answer,
                    "feedback": feedback,
                    "score": score
                })
    
    return response

@router.post("/start")
async def start_interview(
    title: str,
    category: str = "technical",
    difficulty: str = "intermediate",
    user_id: str = "user_1"
):
    interview_id = f"interview_{len(dummy_interviews) + 1}"
    new_interview = {
        "id": interview_id,
        "user_id": user_id,
        "title": title,
        "category": category,
        "difficulty": difficulty,
        "created_date": datetime.now().isoformat(),
        "status": "in_progress",
        "questions": [],
        "overall_score": None,
        "duration_minutes": 0
    }
    
    dummy_interviews.append(new_interview)
    return {"interview_id": interview_id, "interview": new_interview}

@router.get("/{interview_id}")
async def get_interview(interview_id: str):
    interview = next((i for i in dummy_interviews if i["id"] == interview_id), None)
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    
    return {"interview": interview}

@router.get("/user/{user_id}")
async def get_user_interviews(user_id: str, status: Optional[str] = None):
    user_interviews = [i for i in dummy_interviews if i["user_id"] == user_id]
    
    if status:
        user_interviews = [i for i in user_interviews if i["status"] == status]
    
    return {"interviews": user_interviews, "total": len(user_interviews)}

@router.post("/{interview_id}/complete")
async def complete_interview(interview_id: str):
    interview = next((i for i in dummy_interviews if i["id"] == interview_id), None)
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    
    if interview["status"] == "completed":
        raise HTTPException(status_code=400, detail="Interview already completed")
    
    # Calculate overall score
    if interview["questions"]:
        scores = [q["score"] for q in interview["questions"] if "score" in q and q["score"] is not None]
        if scores:
            interview["overall_score"] = sum(scores) / len(scores)
    
    interview["status"] = "completed"
    interview["completed_date"] = datetime.now().isoformat()
    
    return {"interview": interview, "message": "Interview completed successfully"}

@router.get("/questions/bank")
async def get_question_bank(category: Optional[str] = None, difficulty: Optional[str] = None):
    if category and category in question_bank:
        questions = question_bank[category]
    else:
        questions = []
        for cat_questions in question_bank.values():
            questions.extend(cat_questions)
    
    if difficulty:
        questions = [q for q in questions if q["difficulty"] == difficulty]
    
    return {"questions": questions, "total": len(questions)}

@router.post("/{interview_id}/feedback")
async def get_interview_feedback(interview_id: str):
    interview = next((i for i in dummy_interviews if i["id"] == interview_id), None)
    if not interview:
        raise HTTPException(status_code=404, detail="Interview not found")
    
    if not interview["questions"]:
        raise HTTPException(status_code=400, detail="No questions answered yet")
    
    # Generate comprehensive feedback
    feedback = {
        "interview_id": interview_id,
        "overall_score": interview["overall_score"],
        "total_questions": len(interview["questions"]),
        "strengths": [
            "Good technical knowledge",
            "Clear communication",
            "Structured thinking"
        ],
        "areas_for_improvement": [
            "Provide more specific examples",
            "Explain technical concepts more clearly",
            "Ask clarifying questions"
        ],
        "recommendations": [
            "Practice more coding problems",
            "Study system design concepts",
            "Prepare STAR method examples"
        ],
        "question_feedback": interview["questions"]
    }
    
    return {"feedback": feedback}

@router.get("/categories")
async def get_interview_categories():
    categories = list(question_bank.keys())
    return {"categories": categories}

@router.get("/difficulties")
async def get_difficulty_levels():
    difficulties = ["easy", "intermediate", "advanced"]
    return {"difficulties": difficulties}

def generate_feedback(answer: str, expected_keywords: List[str]) -> str:
    """Generate dummy feedback based on answer and expected keywords"""
    keywords_found = [kw for kw in expected_keywords if kw.lower() in answer.lower()]
    
    if len(keywords_found) >= len(expected_keywords) * 0.8:
        return "Excellent answer! You covered most of the key points and provided good detail."
    elif len(keywords_found) >= len(expected_keywords) * 0.5:
        return "Good answer. Consider adding more specific examples and technical details."
    else:
        return "Your answer could be improved. Try to include more relevant technical concepts and examples."

def calculate_score(answer: str, expected_keywords: List[str]) -> int:
    """Calculate dummy score based on answer quality"""
    keywords_found = [kw for kw in expected_keywords if kw.lower() in answer.lower()]
    keyword_score = (len(keywords_found) / len(expected_keywords)) * 60
    
    # Add points for answer length and structure
    length_score = min(20, len(answer.split()) / 5)
    structure_score = 20 if len(answer.split()) > 20 else 10
    
    total_score = int(keyword_score + length_score + structure_score)
    return min(100, max(0, total_score))
