import json
from urllib.parse import urlencode
from urllib.request import urlopen

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def _get_json(url, params):
    with urlopen(f"{url}?{urlencode(params)}", timeout=10) as response:
        return json.load(response)


def weather_tool(city):
    if not isinstance(city, str) or not city.strip() or len(city) > 80:
        return {"ok": False, "error": "A city name is required"}
    name = city.split(",")[0].strip()  # "Coimbatore, India" -> "Coimbatore"
    try:
        # Step 1: city name -> coordinates
        places = _get_json(GEOCODE_URL, {"name": name, "count": 1}).get("results")
        if not places:
            return {"ok": False, "error": f"City not found: {name}"}
        place = places[0]

        # Step 2: coordinates -> weather
        data = _get_json(FORECAST_URL, {
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "forecast_days": 2,
            "timezone": "auto",
        })
        now, daily = data["current"], data["daily"]
        days = [
            {"date": daily["time"][i],
             "max_c": daily["temperature_2m_max"][i],
             "min_c": daily["temperature_2m_min"][i],
             "rain_chance_percent": daily["precipitation_probability_max"][i]}
            for i in range(len(daily["time"]))
        ]
        return {"ok": True, "result": {
            "place": f"{place['name']}, {place.get('country', '')}",
            "temperature_c": now["temperature_2m"],
            "humidity_percent": now["relative_humidity_2m"],
            "wind_kmh": now["wind_speed_10m"],
            "today_and_tomorrow": days,
        }}
    except OSError:  # no internet, timeout or server error
        return {"ok": False, "error": "Weather service could not be reached"}
    except (KeyError, IndexError, ValueError):
        return {"ok": False, "error": "Weather service sent an unexpected reply"}
