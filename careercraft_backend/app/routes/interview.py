from fastapi import APIRouter

router = APIRouter()

@router.get("/question")
async def get_interview_question():
    return {"question": "Tell me about yourself."}

@router.post("/answer")
async def submit_interview_answer(answer: str):
    return {"answer": answer, "feedback": "Placeholder feedback"}
