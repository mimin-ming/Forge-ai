"""Shared interfaces for AI backends."""
from abc import ABC, abstractmethod


class AIBackend(ABC):
    """
    Base interface for AI providers.
    """

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """
        Generate a response from the AI model.
        """
        pass