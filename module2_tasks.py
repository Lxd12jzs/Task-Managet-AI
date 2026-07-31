from pydantic import BaseModel
import httpx
import json
import pathlib

# ---- Задание 1 ----

def call_ollama_sync(prompt: str, model: str = "llama3") -> str:
    url = "http://localhost:11434/api/generate"
    body = {"model": model, "prompt": prompt, "stream": False}
    response = httpx.post(url, json=body, timeout=50.0)
    data = response.json()
    return data["response"]

# ---- Задание 2 ----

class LLMResponse(BaseModel):
    response: str
    done: bool
    
def parse_ollama_response(raw_json: dict) -> LLMResponse:
    return LLMResponse(**raw_json)

# ---- Задание 3 ----

async def call_ollama_async(prompt: str, model: str = "llama3") -> str:
    url = "http://localhost:11434/api/generate"
    body = {"model": model, "prompt": prompt, "stream": False}
    async with httpx.AsyncClient(timeout=50.0) as Client:
        response = await Client.post(url, json=body)
        data = response.json()
        return data["response"]
# ---- Задача 4 ----

class CodeReview(BaseModel):
    score: int
    issues: list[str]
    summary: str
    
def review_code(file_path: str, model: str = "llama3") -> CodeReview:
    file_readed = pathlib.Path(file_path).read_text(encoding="utf-8")
    prompt = f"""Review this Python code. Respond ONLY in JSON.

            Format:
            {{
                "score": <int 1-10>,
                "issues": ["issue 1", "issue 2", "issue 3"],
                "summary": "<brief summary>"
            }}

            Rules:
            - issues MUST be a list of strings, NOT objects
            - Do NOT use {{"issue": "..."}} format
            - Use plain strings: "issue description"

            Code:
            {file_readed}"""
    ollama_response = call_ollama_sync(prompt)
    
    start = ollama_response.find('{')
    end = ollama_response.rfind('}')
    
    if start == -1 or end == -1:
        raise json.JSONDecodeError("No json in LLM response", ollama_response, 0)
    
    json_str = ollama_response[start:end + 1]
    parsed = json.loads(json_str)
    
    return CodeReview(**parsed)
