import requests
from app.config.settings import SERP_API_KEY

def search_hotels(destination, checkin, checkout):
    url = "https://serpapi.com/search.json"

    params = {
        "engine": "google_hotels",
        "q": destination,
        "check_in_date": checkin,
        "check_out_date": checkout,
        "api_key": SERP_API_KEY
    }

    res = requests.get(url, params=params)
    return res.json().get("properties", [])