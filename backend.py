import json
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()


PROJECT_DIR = Path(__file__).resolve().parent
STATIC_DIR = PROJECT_DIR / "static"
RESOURCE_FILE = PROJECT_DIR / "resources.json"

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static",
)


class QuestionRequest(BaseModel):
    question: str



with RESOURCE_FILE.open(encoding="utf-8") as file:
    resources = json.load(file)


@app.get("/")
def show_homepage():
    return FileResponse(STATIC_DIR / "index.html")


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