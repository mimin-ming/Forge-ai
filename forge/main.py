from rich.console import Console
from rich.panel import Panel

from forge.ai.ollama import OllamaBackend


console = Console()


def app():

    console.print(
        Panel.fit(
            "[bold cyan]Forge AI v0.1[/bold cyan]\n\n"
            "Status : Online\n"
            "Backend: Ollama\n"
            "Model  : qwen2.5-coder:1.5b",
            title="Forge",
        )
    )

    ai = OllamaBackend()

    while True:
        prompt = input("\nYou > ")

        if prompt.lower() == "exit":
            break

        response = ai.generate(prompt)

        console.print(
            f"\n[green]Forge >[/green] {response}"
        )