from app.services.serp_client import  google_hotels


def search_hotel(city, check_in, check_out):
    return google_hotels(city, check_in, check_out)