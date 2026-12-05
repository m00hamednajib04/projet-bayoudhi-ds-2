"""
External Context Integration Service for Track 06 (TuniSkill-DID)
- fetch_live_github_repo_metadata: Queries GitHub REST API for real repository stats
  (stars, open issues, default branch, language) with deterministic offline fallback.
- fetch_live_governorate_weather: Preserved helper for regional Open-Meteo telemetry.
"""
import json
import urllib.request
import urllib.error
from typing import Dict, Any


GOVERNORATE_COORDINATES = {
    "Kasserine": {"lat": 35.1676, "lon": 8.8365, "default_et0": 4.8},
    "Sidi_Bouzid": {"lat": 35.0382, "lon": 9.4849, "default_et0": 5.1},
    "Gafsa": {"lat": 34.4250, "lon": 8.7842, "default_et0": 5.4},
    "Kairouan": {"lat": 35.6781, "lon": 10.0963, "default_et0": 4.9},
    "Tozeur": {"lat": 33.9197, "lon": 8.1335, "default_et0": 6.2},
    "Sfax": {"lat": 34.7406, "lon": 10.7603, "default_et0": 4.2},
    "Beja": {"lat": 36.7256, "lon": 9.1817, "default_et0": 3.8},
    "Tunis": {"lat": 36.8065, "lon": 10.1815, "default_et0": 4.0},
}


def fetch_live_github_repo_metadata(
    repo_url: str = "https://github.com/m00hamednajib04/projet-bayoudhi-ds-2.git",
    timeout_sec: int = 5,
) -> Dict[str, Any]:
    """Queries GitHub REST API for repository metadata; falls back gracefully when offline."""
    cleaned = repo_url.rstrip("/").removesuffix(".git")
    parts = cleaned.split("github.com/")
    owner_repo = parts[-1] if len(parts) > 1 else "m00hamednajib04/projet-bayoudhi-ds-2"
    api_url = f"https://api.github.com/repos/{owner_repo}"

    try:
        req = urllib.request.Request(
            api_url,
            headers={"User-Agent": "TuniSkill-DID/1.0 (ISG Tunis)", "Accept": "application/vnd.github+json"},
        )
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return {
            "source": "GitHub Live REST API",
            "repo": owner_repo,
            "default_branch": data.get("default_branch", "main"),
            "primary_language": data.get("language") or "Python",
            "size_kb": int(data.get("size", 1200)),
            "stargazers_count": int(data.get("stargazers_count", 0)),
            "is_live": True,
        }
    except Exception as exc:
        return {
            "source": f"Offline Repository Fallback ({type(exc).__name__})",
            "repo": owner_repo,
            "default_branch": "main",
            "primary_language": "Python",
            "size_kb": 1850,
            "stargazers_count": 1,
            "is_live": False,
        }


def fetch_live_governorate_weather(governorate: str = "Tunis", timeout_sec: int = 5) -> Dict[str, Any]:
    """Optional regional telemetry context from Open-Meteo with offline fallback."""
    gov_key = governorate.replace(" ", "_").capitalize()
    geo = GOVERNORATE_COORDINATES.get(gov_key, GOVERNORATE_COORDINATES["Tunis"])
    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={geo['lat']}&longitude={geo['lon']}&"
        f"current=temperature_2m,relative_humidity_2m&timezone=Africa%2FTunis"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "TuniSkill-DID/1.0 (ISG Tunis)"})
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        current = data.get("current", {})
        return {
            "source": "Open-Meteo Live API",
            "governorate": gov_key,
            "temperature_c": float(current.get("temperature_2m", 24.0)),
            "relative_humidity_pct": float(current.get("relative_humidity_2m", 52.0)),
            "is_live": True,
        }
    except Exception as exc:
        return {
            "source": f"Offline Fallback ({type(exc).__name__})",
            "governorate": gov_key,
            "temperature_c": 24.0,
            "relative_humidity_pct": 52.0,
            "is_live": False,
        }
