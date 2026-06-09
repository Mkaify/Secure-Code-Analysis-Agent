// File: frontend/lib/api.ts
import axios from 'axios';

const API_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analyzeCode = async (codeSnippet: string) => {
  const response = await api.post('/analyze-code', { code_snippet: codeSnippet });
  return response.data;
};

export const analyzeGithub = async (githubUrl: string) => {
  const response = await api.post('/analyze-github', { github_url: githubUrl });
  return response.data;
};