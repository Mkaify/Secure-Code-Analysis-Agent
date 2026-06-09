// File: frontend/app/page.tsx
'use client';

import { useState } from 'react';
import { analyzeCode, analyzeGithub } from '../lib/api';
import { ShieldCheck, ShieldAlert, Loader2, GitBranch, Code2, ArrowRight } from 'lucide-react';

export default function Dashboard() {
  const [inputType, setInputType] = useState<'code' | 'github'>('code');
  const [inputValue, setInputValue] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState('');

  const handleAnalyze = async () => {
    if (!inputValue.trim()) return;
    
    setLoading(true);
    setError('');
    setResult(null);

    try {
      let response;
      if (inputType === 'code') {
        response = await analyzeCode(inputValue);
      } else {
        response = await analyzeGithub(inputValue);
      }
      setResult(response.data);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'An error occurred during analysis.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#FAFAFA] text-gray-900 font-sans p-8">
      <header className="max-w-6xl mx-auto mb-10 border-b border-gray-200 pb-6 flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-light tracking-tight text-gray-900 flex items-center gap-3">
            <ShieldCheck className="text-blue-600" size={32} />
            Secure Code Analysis Agent
          </h1>
          <p className="text-gray-500 mt-2 text-sm">Automated cryptographic vulnerability detection & remediation</p>
        </div>
      </header>

      <main className="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-8">
        
        {/* Left Side: Input Section */}
        <div className="flex flex-col bg-white border border-gray-200 rounded-md shadow-sm overflow-hidden">
          <div className="flex border-b border-gray-200 bg-gray-50">
            <button
              onClick={() => { setInputType('code'); setInputValue(''); setResult(null); }}
              className={`flex-1 flex items-center justify-center gap-2 py-3 text-sm font-medium transition-colors ${inputType === 'code' ? 'bg-white text-blue-600 border-b-2 border-blue-600' : 'text-gray-500 hover:bg-gray-100'}`}
            >
              <Code2 size={16} /> Direct Input
            </button>
            <button
              onClick={() => { setInputType('github'); setInputValue(''); setResult(null); }}
              className={`flex-1 flex items-center justify-center gap-2 py-3 text-sm font-medium transition-colors ${inputType === 'github' ? 'bg-white text-blue-600 border-b-2 border-blue-600' : 'text-gray-500 hover:bg-gray-100'}`}
            >
              <GitBranch size={16} /> GitHub URL
            </button>
          </div>

          <div className="grow flex flex-col">
            {inputType === 'code' ? (
              <textarea
                className="w-full grow p-4 focus:outline-none font-mono text-sm resize-none text-gray-800 bg-white min-h-[300px]"
                placeholder="Paste your vulnerable Python code here..."
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
              />
            ) : (
              <div className="p-6 grow bg-white flex flex-col justify-center">
                <label className="block text-sm font-medium text-gray-700 mb-2">Target File URL</label>
                <input
                  type="url"
                  className="w-full p-3 border border-gray-300 rounded focus:outline-none focus:ring-1 focus:ring-blue-500 font-mono text-sm"
                  placeholder="https://github.com/user/repo/blob/main/file.py"
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                />
              </div>
            )}
          </div>

          <div className="bg-gray-50 p-4 border-t border-gray-200">
            <button
              onClick={handleAnalyze}
              disabled={loading || !inputValue.trim()}
              className="w-full bg-gray-900 hover:bg-black text-white font-medium py-2.5 px-4 rounded transition-colors flex items-center justify-center gap-2 disabled:opacity-50"
            >
              {loading ? <Loader2 className="animate-spin" size={18} /> : null}
              {loading ? 'Running Security Audit...' : 'Execute Analysis'}
            </button>
          </div>
        </div>

        {/* Right Side: Results Section */}
        <div className="flex flex-col bg-white border border-gray-200 rounded-md shadow-sm overflow-hidden h-full min-h-[500px]">
          <div className="bg-gray-50 px-4 py-3 border-b border-gray-200 text-sm font-medium text-gray-700 flex items-center gap-2">
            Agent Audit Report <ArrowRight size={14} className="text-gray-400"/>
          </div>
          <div className="p-6 overflow-y-auto bg-white">
            {error && (
              <div className="p-4 bg-red-50 text-red-700 border border-red-100 rounded-md text-sm">
                {error}
              </div>
            )}
            
            {!result && !error && !loading && (
              <div className="h-full flex flex-col items-center justify-center text-gray-400 gap-4 mt-20">
                <ShieldAlert size={40} className="opacity-20" />
                <p className="text-sm">Awaiting source code for analysis.</p>
              </div>
            )}

            {result && (
              <div className="space-y-8 animate-in fade-in duration-500">
                <div>
                  <h3 className="text-[10px] font-bold uppercase tracking-wider text-gray-400 mb-1">Identified Vulnerability</h3>
                  <div className="flex items-start justify-between">
                    <p className="text-lg font-semibold text-gray-900">{result.vulnerability_name}</p>
                    <span className={`inline-block px-2.5 py-1 rounded text-xs font-semibold ${result.risk_level.toLowerCase() === 'critical' ? 'bg-red-100 text-red-700' : 'bg-yellow-100 text-yellow-700'}`}>
                      {result.risk_level}
                    </span>
                  </div>
                </div>

                <div>
                  <h3 className="text-[10px] font-bold uppercase tracking-wider text-gray-400 mb-2">Agent Explanation</h3>
                  <p className="text-gray-600 text-sm leading-relaxed bg-gray-50 p-4 rounded border border-gray-100">
                    {result.explanation}
                  </p>
                </div>

                <div>
                  <h3 className="text-[10px] font-bold uppercase tracking-wider text-gray-400 mb-2">Remediated Implementation</h3>
                  <div className="border border-green-200 rounded overflow-hidden">
                    <div className="bg-green-50 px-3 py-1.5 border-b border-green-200 text-xs text-green-700 font-medium">
                      Secure Patch Generated
                    </div>
                    <pre className="bg-[#1E1E1E] text-[#D4D4D4] p-4 overflow-x-auto font-mono text-[13px] leading-relaxed">
                      <code>{result.remediated_code}</code>
                    </pre>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}