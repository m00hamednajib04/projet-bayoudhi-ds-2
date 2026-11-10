"""
Tunisian Darja LLM API Service (Groq API & Local Ollama Support)
Translates and structures colloquial Tunisian Darja / Arabizi / Arabic voice transcripts
into machine-readable intent JSON using high-speed LLMs.
"""
import json
import os
import urllib.request
import urllib.error
from typing import Dict, Any, Optional


DARJA_SYSTEM_PROMPT = """You are an expert NLP parser for Tunisian Darja (Arabic script, Arabizi, and French-Tunisian loanwords) in the agricultural and resource management sector.
Given a farmer or citizen message, extract the following JSON object:
{
  "governorate": "Kasserine" | "Sidi_Bouzid" | "Gafsa" | "Kairouan" | "Tozeur" | "Sfax" | "Beja" | "Tunis",
  "intent_type": "URGENT_QUOTA_AND_ANOMALY_CHECK" | "ROUTINE_STATUS_QUERY",
  "requested_units": <float in liters or units, default 3200 if urgent, 1800 if routine>,
  "urgency_level": "HIGH" | "NORMAL",
  "dialect_features": ["list of recognized Darja tokens e.g. 'sonda', 'chahat', 'atchan'"]
}
Output pure JSON only, without markdown fences or additional explanation."""


def parse_darja_with_llm(raw_text: str, api_key: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """
    Attempts to parse Tunisian Darja using Groq's high-speed LLaMA 3.3 API.
    Returns None if no API key is available or on network failure, allowing fallback.
    """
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
                "User-Agent": "TuniSovereign-AI/1.0",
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

