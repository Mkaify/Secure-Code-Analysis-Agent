import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize the Gemini client using the API key from the environment
# Make sure you have GEMINI_API_KEY=your_key_here in your backend/.env file
client = genai.Client()

from app.core.prompts import SYSTEM_PROMPT, build_user_prompt

def analyze_code_with_gemini(code: str, guidelines: str) -> dict:
    """
    Sends the code and RAG context to Gemini and returns the structured JSON analysis.
    """
    user_message = build_user_prompt(code, guidelines)
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[
                types.Content(role="user", parts=[types.Part.from_text(text=SYSTEM_PROMPT)]),
                types.Content(role="user", parts=[types.Part.from_text(text=user_message)])
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.2 # Low temperature for more deterministic, factual security analysis
            )
        )
        
        # Parse the JSON string returned by Gemini into a Python dictionary
        result_dict = json.loads(response.text)
        return result_dict
        
    except Exception as e:
        raise Exception(f"LLM Analysis failed: {str(e)}")