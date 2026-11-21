import requests

from forge.ai.backend import AIBackend


class OllamaBackend(AIBackend):

    def __init__(
        self,
        model: str = "qwen2.5-coder:1.5b",
        url: str = "http://localhost:11434",
    ):
        self.model = model
        self.url = url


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