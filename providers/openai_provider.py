"""OpenAI provider implementation."""

from openai import OpenAI
from .base_provider import BaseAIProvider, AIResponse


class OpenAIProvider(BaseAIProvider):
    """OpenAI API provider implementation."""

    def __init__(self, api_key: str):
        """
        Initialize OpenAI provider.

        Args:
            api_key: OpenAI API key
        """
        super().__init__(api_key)
        self.client = OpenAI(api_key=self.api_key)

    def generate_response(
        self,
        prompt: str,
        cv_text: str,
        model_id: str
    ) -> AIResponse:
        """
        Generate a response using OpenAI's API.

        Args:
            prompt: User's prompt/question
            cv_text: Extracted text from CV PDF
            model_id: OpenAI model identifier (e.g., 'gpt-4o')

        Returns:
            AIResponse object containing content and token usage

        Raises:
            Exception: If API call fails
        """
        try:
            system_message = (
                "You are an expert CV/Resume analyzer. "
                "Analyze the provided CV and answer the user's questions accurately."
            )
            
            user_message = f"""
CV Content:
{cv_text}

User's Question/Request:
{prompt}
"""
            
            response = self.client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            content = response.choices[0].message.content
            usage = response.usage
            
            return AIResponse(
                content=content,
                input_tokens=usage.prompt_tokens,
                output_tokens=usage.completion_tokens,
                model_id=model_id
            )
        
        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")

    def test_connection(self) -> bool:
        """
        Test OpenAI API connection.

        Returns:
            True if connection successful, False otherwise
        """
        try:
            self.client.models.list()
            return True
        except Exception:
            return False
