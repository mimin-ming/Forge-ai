import requests

from forge.ai.backend import AIBackend
from forge.config.settings import load_config


class OllamaBackend(AIBackend):

    def __init__(self):

        config = load_config()

        self.model = config["model"]
        self.url = config["url"]


    def generate(self, prompt: str) -> str:

        response = requests.post(
            f"{self.url}/api/generate",
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False,
            },
            timeout=120,
        )

        response.raise_for_status()

        data = response.json()

        return data["response"]