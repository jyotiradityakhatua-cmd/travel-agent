import requests
from app.config.settings import SERP_API_KEY


BASE_URL = "https://serpapi.com/search"


def google_flights(origin, destination, date):
    params = {
        "engine": "google_flights",
        "departure_id": origin,
        "arrival_id": destination,
        "outbound_date": date,
        "type": "2",
        "currency": "USD",
        "api_key": SERP_API_KEY
    }

    r = requests.get(BASE_URL, params=params, timeout=20)
    data = r.json()

    return {
        "best": data.get("best_flights", [])[:5],
        "other": data.get("other_flights", [])[:5]
    }


def google_hotels(city, check_in, check_out):
    params = {
        "engine": "google_hotels",
        "q": city,
        "check_in_date": check_in,
        "check_out_date": check_out,
        "api_key": SERP_API_KEY
    }

    r = requests.get(BASE_URL, params=params, timeout=20)
    data = r.json()

    return data.get("properties", [])[:5]