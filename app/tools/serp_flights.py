import requests
from app.config.settings import SERP_API_KEY

def search_flights(origin, destination, date):
    url = "https://serpapi.com/search.json"

    params = {
        "engine": "google_flights",
        "departure_id": origin,
        "arrival_id": destination,
        "outbound_date": date,
        "api_key": SERP_API_KEY
    }

    res = requests.get(url, params=params)
    return res.json().get("best_flights", [])