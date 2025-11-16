"""
Weather service using WeatherAPI.com
"""
import os
import requests
from typing import Optional, Dict, Any

WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY')


def geocode_location(query: str) -> Optional[Dict[str, Any]]:
    """Use Nominatim (OpenStreetMap) to geocode free-form location strings."""
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": query, "format": "json", "limit": 1}
    resp = requests.get(url, params=params, headers={"User-Agent": "FastAPI-Weather-App"}, timeout=10)
    if resp.status_code != 200:
        return None
    data = resp.json()
    if not data:
        return None
    first = data[0]
    return {"lat": float(first['lat']), "lon": float(first['lon']), "display_name": first.get('display_name')}


def get_current_weather_by_coords(lat: float, lon: float) -> Dict[str, Any]:
    """Get current weather using WeatherAPI.com"""
    if not WEATHER_API_KEY:
        raise RuntimeError('WEATHER_API_KEY not set')

    url = "http://api.weatherapi.com/v1/current.json"
    params = {"key": WEATHER_API_KEY, "q": f"{lat},{lon}", "aqi": "no"}

    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()

    return {
        "coord": {"lon": lon, "lat": lat},
        "weather": [{"description": data['current']['condition']['text']}],
        "main": {
            "temp": data['current']['temp_c'],
            "feels_like": data['current']['feelslike_c'],
            "humidity": data['current']['humidity'],
            "pressure": data['current']['pressure_mb']
        },
        "wind": {"speed": data['current']['wind_kph'] / 3.6},
        "name": data['location']['name']
    }


def get_forecast_by_coords(lat: float, lon: float) -> Dict[str, Any]:
    """Get 5-day forecast using WeatherAPI.com"""
    if not WEATHER_API_KEY:
        raise RuntimeError('WEATHER_API_KEY not set')

    url = "http://api.weatherapi.com/v1/forecast.json"
    params = {"key": WEATHER_API_KEY, "q": f"{lat},{lon}", "days": 5, "aqi": "no"}

    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()

    forecast_list = []
    for day in data['forecast']['forecastday']:
        forecast_list.append({
            "date": day['date'],
            "temp_max": day['day']['maxtemp_c'],
            "temp_min": day['day']['mintemp_c'],
            "condition": day['day']['condition']['text'],
            "humidity": day['day']['avghumidity']
        })

    return {"location": data['location']['name'], "forecast": forecast_list}
