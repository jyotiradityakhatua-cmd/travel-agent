# from app.llm.ollama_client import OllamaClient

# llm = OllamaClient()

# def build_itinerary(destination, interests, flights, hotels, days=5):

#     prompt = f"""
# Create a {days}-day travel plan.

# Destination: {destination}
# Interests: {interests}

# Flights:
# {flights}

# Hotels:
# {hotels}

# Return ONLY Markdown:
# - Day-wise plan
# - Food
# - Places
# - Travel tips
# """

#     return llm.chat([
#         {"role": "user", "content": prompt}
#     ])


from app.llm.ollama_client import OllamaClient

llm = OllamaClient()

def build_itinerary(destination, interests, flights, hotels):

    prompt = f"""
You are a senior travel planner.

Create a detailed travel itinerary.

Destination: {destination}
Interests: {interests}

Flights:
{flights}

Hotels:
{hotels}

Return ONLY Markdown.
Include:
- Day-wise plan
- Best flight suggestion
- Hotel recommendation
- Food
- Attractions
"""

    return llm.chat([
        {"role": "user", "content": prompt}
    ])