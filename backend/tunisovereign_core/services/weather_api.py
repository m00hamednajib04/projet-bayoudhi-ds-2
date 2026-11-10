"""
Open-Meteo Weather & FAO-56 Evapotranspiration (ET0) API Service
Provides live agro-climatic context across Tunisian interior and coastal governorates.
Requires no API key (Free & Open Source).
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


def fetch_live_governorate_weather(governorate: str = "Kasserine", timeout_sec: int = 5) -> Dict[str, Any]:
    """
    Fetches real-time temperature, humidity, wind speed, and FAO-56 reference
    evapotranspiration (ET0) from Open-Meteo for any Tunisian governorate.
    Falls back gracefully if offline.
    """
    gov_key = governorate.replace(" ", "_").capitalize()
    geo = GOVERNORATE_COORDINATES.get(gov_key, GOVERNORATE_COORDINATES["Kasserine"])

    url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={geo['lat']}&longitude={geo['lon']}&"
        f"current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&"
        f"daily=et0_fao_evapotranspiration,temperature_2m_max&"
        f"timezone=Africa%2FTunis"
    )

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "TuniSovereign-AI/1.0 (ISG Tunis)"})
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            data = json.loads(resp.read().decode("utf-8"))

        current = data.get("current", {})
        daily = data.get("daily", {})

        et0_list = daily.get("et0_fao_evapotranspiration", [])
        et0_today = float(et0_list[0]) if et0_list and et0_list[0] is not None else geo["default_et0"]

        return {
            "source": "Open-Meteo Live API",
            "governorate": gov_key,
            "latitude": geo["lat"],
            "longitude": geo["lon"],
            "temperature_c": float(current.get("temperature_2m", 28.5)),
            "relative_humidity_pct": float(current.get("relative_humidity_2m", 45.0)),
            "wind_speed_kmh": float(current.get("wind_speed_10m", 12.0)),
            "fao_et0_evapotranspiration_mm": et0_today,
            "is_live": True,
        }
    except Exception as exc:
        # High-availability offline fallback
        return {
            "source": f"Offline Diurnal Fallback ({type(exc).__name__})",
            "governorate": gov_key,
            "latitude": geo["lat"],
            "longitude": geo["lon"],
            "temperature_c": 28.5,
            "relative_humidity_pct": 45.0,
            "wind_speed_kmh": 14.0,
            "fao_et0_evapotranspiration_mm": geo["default_et0"],
            "is_live": False,
        }


if __name__ == "__main__":
    for g in ["Kasserine", "Sidi_Bouzid", "Gafsa"]:
        info = fetch_live_governorate_weather(g)
        print(f"[{info['governorate']}] Temp: {info['temperature_c']}°C | Humidity: {info['relative_humidity_pct']}% | ET0: {info['fao_et0_evapotranspiration_mm']}mm (Live: {info['is_live']})")

