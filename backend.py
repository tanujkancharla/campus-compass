from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


class QuestionRequest(BaseModel):
    question: str


resources = [
        {
        "keywords": ["financial aid", "fafsa", "scholarship", "financial assistance"],
        "name": "Financial Aid",
        "description": "Find information about financial aid and scholarships.",
        "url": "https://www.csueastbay.edu/financialaid/",
    },
    {
        "keywords": ["counseling", "counselor", "mental health", "stress"],
        "name": "Student Health & Counseling Services",
        "description": "Find CSUEB counseling and student health information.",
        "url": "https://www.csueastbay.edu/shcs/counseling/",
    },
    {
        "keywords": ["tutoring", "writing help", "study support", "academic support"],
        "name": "Student Center for Academic Achievement",
        "description": "Find tutoring and academic support options.",
        "url": "https://www.csueastbay.edu/scaa/",
    },
]


@app.get("/")
def show_homepage():
    return FileResponse("static/index.html")


@app.post("/api/ask")
def answer_question(request: QuestionRequest):
    question = request.question.strip().lower()

    
    for resource in resources:
        for keyword in resource["keywords"]:
            if keyword in question:
                return {
                    "answer": (
                        f"{resource['name']}: {resource['description']} "
                        f"Visit: {resource['url']}"
                    )
                }

    
    return {
        "answer": (
            "I couldn't find a matching resource yet. Try asking about "
            "advising, transfer support, or international student resources."
        )
    }