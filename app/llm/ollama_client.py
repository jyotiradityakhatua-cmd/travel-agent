import requests

class OllamaClient:
    def __init__(self, model="llama3"):
        self.model = model
        self.url = "http://localhost:11434/api/chat"

    def chat(self, messages):
        res = requests.post(
            self.url,
            json={
                "model": self.model,
                "messages": messages,
                "stream": False
            }
        )
        return res.json()["message"]["content"]