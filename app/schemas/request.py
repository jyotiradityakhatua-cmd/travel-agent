# from pydantic import BaseModel

# class TravelRequest(BaseModel):
#     origin: str
#     destination: str
#     departure_date: str
#     return_date: str | None = None
#     interests: str = "sightseeing"
from pydantic import BaseModel
from typing import Optional, List

class TripRequest(BaseModel):
    origin: str
    destination: str
    departure_date: str
    return_date: Optional[str] = None
    interests: List[str] = []