# 🛡️ Secure Code Analysis & Cryptography Assistant

> An AI-driven, task-oriented agent designed to autonomously detect, explain, and remediate cryptographic misuses in source code utilizing Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG).

## 📖 Project Overview
The Secure Code Analysis & Cryptography Assistant bridges the critical gap between vulnerability detection and developer comprehension. Traditional Static Application Security Testing (SAST) tools frequently generate high false-positive rates and output cryptic error codes that slow down development pipelines. 

This multi-agent system solves that bottleneck. By acting as a context-aware virtual security auditor, it not only identifies logical flaws—such as weak key generation, deprecated hashing algorithms, and insecure cipher modes—but also provides actionable, educational explanations grounded in official security standards, alongside production-ready remediated code patches.

---

## 🏗️ System Architecture

The system is modeled on a modern multi-agent framework, divided into three distinct operational tiers: Perception (Frontend), Pipeline (Backend), and Cognition (LLM + Memory).

```mermaid
graph TD
    A[User / Developer] -->|Inputs Code or Repo URL| B(Next.js Dashboard)
    B -->|API Request| C{FastAPI Backend}
    C -->|1. Fetch & Sanitize| C
    C -->|2. Semantic Query| D[(ChromaDB RAG Memory)]
    D -->|3. NIST/OWASP Guidelines| C
    C -->|4. Authoritative Prompt| E((Gemini 2.5 Flash API))
    E -->|5. Structured JSON Report| C
    C -->|6. Audit Packet| B
    B -->|Displays Security Report| A
```

## 🛠️ Technology Stack
**Frontend:** Next.js, React, Tailwind CSS, Lucide-React, Axios

**Backend:** Python, FastAPI, Uvicorn, Requests

**AI Engine:** Google Gemini 2.5 Flash

**Vector Database (RAG):** ChromaDB, HuggingFace Sentence-Transformers


## 🚀 Setup & Installation
#### Prerequisites
Ensure you have the following installed on your machine:

**Python** (v3.9 or higher)

**Node.js** (v24 LTS or higher)

**Google Gemini API Key** (Free tier is sufficient)

### 1. Backend Initialization
Open a terminal and navigate to the backend directory.
```
cd backend

# Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt
```
Create a .env file in the root of the backend directory and add your API key:
```
GEMINI_API_KEY=your_actual_api_key_here
```
#### Seed the Knowledge Base:
Run the seeding script once to populate the local RAG vector database with security standards.
```
python app/data/seed_db.py
```
#### Start the Server:
```
uvicorn app.main:app --reload
```
The backend is now running on http://localhost:8000.

### 2. Frontend Initialization
Open a new terminal and navigate to the frontend directory.
```
cd frontend

# Install Node modules
npm install

# Start the development server
npm run dev
```
The dashboard is now running on http://localhost:3000.

## 💡 Usage Guidelines
**Access the Dashboard:** Open your web browser and navigate to http://localhost:3000.

**Select Input Method:**

**Direct Input:** Paste raw Python or cryptographic implementation code directly into the workspace.

**GitHub URL:** Paste a raw file link to a specific module within a public GitHub repository. The agent will autonomously fetch and parse the code.

**Execute Audit:** Click "Run Security Audit".

**Review Results:** The agent will retrieve relevant guidelines from its RAG memory, analyze the code's semantic logic, and output a structured report highlighting the specific failure, the risk level, an educational explanation, and a secure code patch.
