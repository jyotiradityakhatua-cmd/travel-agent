# from app.services.serp_flights import get_flights

# def search_flight(
#     origin: str,
#     destination: str,
#     departure_date: str,
#     return_date: str | None = None
# ):
#     data = get_flights(
#         origin,
#         destination,
#         departure_date,
#         return_date
#     )

#     outbound_flights = []
#     return_flights = []

#     if "best_flights" in data:
#         outbound_flights.extend(data["best_flights"])

#     if "other_flights" in data:
#         outbound_flights.extend(data["other_flights"])

   
#     if return_date:
#         return_flights = data.get(
#             "return_flights",
#             []
#         )

#     return {
#         "trip_type": (
#             "round_trip"
#             if return_date
#             else "one_way"
#         ),
#         "outbound_flights": outbound_flights[:5],
#         "return_flights": return_flights[:5]
#     }
# from app.services.serp_flights import (
#     get_one_way_flights
# )

# def search_flight(
#     origin,
#     destination,
#     departure_date,
#     return_date=None
# ):

#     outbound = get_one_way_flights(
#         origin,
#         destination,
#         departure_date
#     )

#     outbound_results = (
#         outbound.get("best_flights", [])
#         + outbound.get("other_flights", [])
#     )

#     return_results = []

#     if return_date:

#         return_data = get_one_way_flights(
#             destination,
#             origin,
#             return_date
#         )

#         return_results = (
#             return_data.get("best_flights", [])
#             + return_data.get(
#                 "other_flights",
#                 []
#             )
#         )

#     return {
#         "trip_type":
#             "round_trip"
#             if return_date
#             else "one_way",

#         "outbound_flights":
#             outbound_results[:5],

#         "return_flights":
#             return_results[:5]
#     }
# 

from app.services.serp_client import google_flights


def search_flight(origin, destination, departure_date, return_date=None):

    outbound = google_flights(origin, destination, departure_date)

    return_flights = []

    if return_date:
        return_flights = google_flights(destination, origin, return_date)

    return {
        "outbound_flights": outbound["best"] + outbound["other"],
        "return_flights": return_flights["best"] + return_flights["other"],
    }