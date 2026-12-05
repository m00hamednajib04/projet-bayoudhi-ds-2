"""
Tunisian Darja LLM API Service (Groq API Support + Deterministic Fallback)
Translates colloquial Tunisian Darja / Arabizi / French-Tunisian academic queries
for Track 06 (TuniSkill-DID) into structured audit intent JSON.
"""
import json
import os
import urllib.request
import urllib.error
from typing import Dict, Any, Optional


DARJA_SYSTEM_PROMPT = """You are an expert NLP parser for Tunisian Darja (Arabic script, Arabizi, and French-Tunisian loanwords) in Tunisian university software engineering & skills auditing (TuniSkill-DID).
Given a student or recruiter message, extract the following JSON object:
{
  "university": "ISG Tunis" | "ESEN Manouba" | "ENSI Tunis" | "IHEC Carthage" | "ISET Kasserine",
  "category": "SOFTWARE_ARCHITECTURE" | "AI_ENGINEERING" | "BLOCKCHAIN_ZK",
  "intent_type": "URGENT_SKILL_AUDIT_AND_VC_ISSUE" | "ROUTINE_STATUS_QUERY",
  "claimed_score": <float 0..100, default 98 if urgent audit>,
  "urgency_level": "HIGH" | "NORMAL",
  "dialect_features": ["list of recognized Darja/French tokens e.g. 'ba3atht', 'audit', 'github', 'diplome'"]
}
Output pure JSON only, without markdown fences or additional explanation."""


def parse_darja_with_llm(raw_text: str, api_key: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Attempts to parse Tunisian Darja using Groq's LLaMA 3.3 API; returns None on fallback."""
    key = api_key or os.getenv("GROQ_API_KEY")
    if not key or key.startswith("gsk_your_free"):
        return None

    url = "https://api.groq.com/openai/v1/chat/completions"
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "system", "content": DARJA_SYSTEM_PROMPT},
            {"role": "user", "content": raw_text},
        ],
        "temperature": 0.1,
        "response_format": {"type": "json_object"},
    }

    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
                "User-Agent": "TuniSkill-DID/1.0",
            },
        )
        with urllib.request.urlopen(req, timeout=4) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"]
            parsed = json.loads(content)
            parsed["source"] = "Groq LLaMA-3.3 Live API"
            return parsed
    except Exception:
        return None
