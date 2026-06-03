# 
# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware

# from app.agent.travel_agent import TravelAgent
# from app.agent.chat_agent import TravelChatAgent
# from app.schemas.request import TripRequest
# from app.schemas.chat import ChatRequest

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# agent = TravelAgent()
# chat_agent = TravelChatAgent()



# # @app.post("/plan-trip")
# # def plan_trip(req: TripRequest):
# #     return agent.run(req)



# @app.post("/chat")
# def chat(req: TripRequest):
#     return chat_agent.run(req.message)

# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel
# from app.schemas.chat import ChatRequest
# from app.agent.chat_agent import TravelChatAgent

# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# agent = TravelChatAgent()


# # class ChatRequest(BaseModel):
# #     message: str


# @app.post("/chat")
# def chat(req: ChatRequest):
#     return agent.run(req.message)

from fastapi import FastAPI
from pydantic import BaseModel
from app.agent.travel_agent import TravelAgent


app = FastAPI()
agent = TravelAgent()


class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    return agent.run(req.message)