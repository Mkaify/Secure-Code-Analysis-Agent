from pydantic import BaseModel, HttpUrl

class CodeAnalysisRequest(BaseModel):
    code_snippet: str

class GithubAnalysisRequest(BaseModel):
    github_url: HttpUrl