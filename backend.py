import json
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI()

PROJECT_DIR = Path(__file__).resolve().parent
STATIC_DIR = PROJECT_DIR / "static"
RESOURCE_FILE = PROJECT_DIR / "resources.json"

OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL_NAME = "llama3.2:1b"

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static",
)


class QuestionRequest(BaseModel):
    question: str


with RESOURCE_FILE.open(encoding="utf-8") as file:
    resources = json.load(file)


def get_ai_search_terms(question: str) -> str:
    resource_keywords = "\n".join(
        f"{resource['name']}: {', '.join(resource['keywords'])}"
        for resource in resources
    )

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You expand search terms for a campus resource finder. "
                    "Use the provided resource names and keywords. Return only "
                    "short comma-separated search phrases that match the student's "
                    "question. Do not answer the question or invent resources."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Campus resources and keywords:\n{resource_keywords}\n\n"
                    f"Student question:\n{question}"
                ),
            },
        ],
        "stream": False,
        "options": {"temperature": 0},
    }

    request_data = json.dumps(payload).encode("utf-8")
    ollama_request = Request(
        OLLAMA_URL,
        data=request_data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(ollama_request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result["message"]["content"].strip()
    except (URLError, TimeoutError, KeyError, json.JSONDecodeError):
        return ""


def find_resource(search_text: str):
    for resource in resources:
        for keyword in resource["keywords"]:
            if keyword in search_text:
                return resource
    return None


@app.get("/")
def show_homepage():
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/ask")
def answer_question(request: QuestionRequest):
    question = request.question.strip().lower()
    resource = find_resource(question)

    if resource is None:
        ai_search_terms = get_ai_search_terms(question).lower()
        resource = find_resource(ai_search_terms)

    if resource is not None:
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