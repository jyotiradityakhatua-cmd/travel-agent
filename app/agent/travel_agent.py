# 

import json
from app.llm.ollama_client import OllamaClient
from app.tools.serp_flights import search_flights
from app.tools.serp_hotels import search_hotels
from app.tools.build_itinerary import build_itinerary

class TravelAgent:

    def __init__(self):
        self.llm = OllamaClient()


    def extract_trip(self, message: str):

        prompt = f"""
Extract structured travel data.

Return ONLY JSON:
{{
  "origin": "",
  "destination": "",
  "date": "",
  "interests": ""
}}

User:
{message}
"""

        res = self.llm.chat([
            {"role": "user", "content": prompt}
        ])

        try:
            start = res.find("{")
            end = res.rfind("}") + 1
            return json.loads(res[start:end])
        except:
            raise Exception("Invalid LLM extraction output")

    # 2. Run tools
    def run_tools(self, data):

        flights = search_flights(
            data["origin"],
            data["destination"],
            data["date"]
        )

        hotels = search_hotels(
            data["destination"],
            data["date"],
            data["date"]
        )

        return flights, hotels


    def generate_final(self, data, flights, hotels):

        return build_itinerary(
            data["destination"],
            data["interests"],
            flights,
            hotels
        )


    def run(self, message: str):

        data = self.extract_trip(message)

        flights, hotels = self.run_tools(data)

        final_markdown = self.generate_final(data, flights, hotels)

        return {
            "markdown": final_markdown
        }