import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from models import PromptRequest
from services.openai_services import call_openai
from services.claude_services import call_claude
from services.gemini_services import call_gemini
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    file_path = os.path.join("templates", "index.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

@app.post("/compare")
async def compare_llms(data: PromptRequest):
    results = await asyncio.gather(
        call_openai(data.prompt),
        call_claude(data.prompt),
        call_gemini(data.prompt)
    )

    return {
        "OpenAI": results[0],
        "claude": results[1],
        "Gemini": results[2]
    }
