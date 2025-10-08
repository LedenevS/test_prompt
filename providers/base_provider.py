"""Base class for AI provider implementations."""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
from dataclasses import dataclass


@dataclass
class AIResponse:
    """
    Structured response from AI provider containing content and usage information.
    
    Attributes:
        content: The generated response text
        input_tokens: Number of input tokens used
        output_tokens: Number of output tokens generated
        model_id: Model identifier used for generation
    """
    content: str
    input_tokens: int
    output_tokens: int
    model_id: str

    @property
    def total_tokens(self) -> int:
        """
        Calculate total tokens used.
        
        Returns:
            Sum of input and output tokens
        """
        return self.input_tokens + self.output_tokens


class BaseAIProvider(ABC):
    """Abstract base class for AI provider implementations."""

    def __init__(self, api_key: str):
        """
        Initialize AI provider with API key.

        Args:
            api_key: API key for authentication
        """
        self.api_key = api_key
        self._validate_api_key()

    def _validate_api_key(self) -> None:
        """
        Validate that API key is provided.

        Raises:
            ValueError: If API key is empty or None
        """
        if not self.api_key or self.api_key.strip() == "":
            raise ValueError(f"{self.__class__.__name__} requires a valid API key")

    @abstractmethod
    def generate_response(
        self,
        prompt: str,
        cv_text: str,
        model_id: str
    ) -> AIResponse:
        """
        Generate a response using the AI model.

        Args:
            prompt: User's prompt/question
            cv_text: Extracted text from CV PDF
            model_id: Model identifier to use

        Returns:
            AIResponse object containing content and token usage

        Raises:
            Exception: If API call fails
        """
        pass

    @abstractmethod
    def test_connection(self) -> bool:
        """
        Test if the API connection is working.

        Returns:
            True if connection successful, False otherwise
        """
        pass
