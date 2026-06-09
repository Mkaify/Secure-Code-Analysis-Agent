from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # 1. Import the middleware
from app.models.schemas import CodeAnalysisRequest, GithubAnalysisRequest
from app.services.github import fetch_github_code
from app.services.rag import retrieve_guidelines
from app.services.llm import analyze_code_with_gemini

app = FastAPI(title="Secure Code Analysis & Cryptography Assistant")

# 2. Add the CORS middleware block
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Explicitly allow your Next.js frontend
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods including OPTIONS, GET, POST
    allow_headers=["*"],  # Allows all headers
)

@app.get("/")
async def health_check():
    return {"status": "Active", "message": "Agent backend is running."}

@app.post("/api/analyze-code")
async def analyze_code(request: CodeAnalysisRequest):
    sanitized_code = request.code_snippet.strip()
    if not sanitized_code:
        raise HTTPException(status_code=400, detail="Code snippet cannot be empty.")
    
    try:
        retrieved_guidelines = retrieve_guidelines(sanitized_code)
        context_text = "\n".join(retrieved_guidelines) if retrieved_guidelines else ""
        analysis_result = analyze_code_with_gemini(sanitized_code, context_text)
        
        return {
            "status": "success",
            "data": analysis_result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/analyze-github")
async def analyze_github(request: GithubAnalysisRequest):
    try:
        raw_code = fetch_github_code(str(request.github_url))
        sanitized_code = raw_code.strip()
        
        retrieved_guidelines = retrieve_guidelines(sanitized_code)
        context_text = "\n".join(retrieved_guidelines) if retrieved_guidelines else ""
        analysis_result = analyze_code_with_gemini(sanitized_code, context_text)
        
        return {
            "status": "success", 
            "data": analysis_result
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))