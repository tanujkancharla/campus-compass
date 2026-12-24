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
        "keywords": [
            "international", "visa", "f-1", "i-20",
            "immigration", "study abroad",
        ],
        "name": "Center for International Education",
        "description": "Find international student and study abroad information.",
        "url": "https://www.csueastbay.edu/cie/",
    },
    {
        "keywords": [
            "transfer", "transfer credit", "community college",
            "transferring",
        ],
        "name": "Transfer Student Programs",
        "description": "Find information and support for transfer students.",
        "url": "https://www.csueastbay.edu/transfers/",
    },
    {
        "keywords": [
            "advising", "advisor", "academic planning", "course planning",
            "degree plan", "choose classes", "plan my classes",
            "graduation requirements",
        ],
        "name": "Advising Resource Center",
        "description": "Get help connecting with academic advising.",
        "url": "https://www.csueastbay.edu/advising/",
    },
    {
        "keywords": [
            "financial aid", "fafsa", "scholarship", "financial assistance",
            "pay tuition", "paying for college", "tuition help", "grants",
            "student loans",
        ],
        "name": "Financial Aid",
        "description": "Find information about financial aid and scholarships.",
        "url": "https://www.csueastbay.edu/financialaid/",
    },
    {
        "keywords": [
            "counseling", "counselor", "mental health", "stress",
            "therapy", "anxiety",
        ],
        "name": "Student Health & Counseling Services",
        "description": "Find CSUEB counseling and student health information.",
        "url": "https://www.csueastbay.edu/shcs/counseling/",
    },
    {
        "keywords": [
            "tutoring", "writing help", "study support", "academic support",
            "help with homework", "writing tutor",
        ],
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
            "I couldn't find a matching resource yet. Try asking about advising, "
            "transfer support, international education, financial aid, counseling, "
            "or tutoring."
        )
    }