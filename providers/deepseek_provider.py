"""DeepSeek provider implementation."""

from openai import OpenAI
from .base_provider import BaseAIProvider, AIResponse


class DeepSeekProvider(BaseAIProvider):
    """DeepSeek API provider implementation using OpenAI-compatible API."""

    BASE_URL = "https://api.deepseek.com"

    def __init__(self, api_key: str):
        """
        Initialize DeepSeek provider.

        Args:
            api_key: DeepSeek API key
        """
        super().__init__(api_key)
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.BASE_URL
        )

    def generate_response(
        self,
        prompt: str,
        cv_text: str,
        model_id: str
    ) -> AIResponse:
        """
        Generate a response using DeepSeek's API.

        Args:
            prompt: User's prompt/question
            cv_text: Extracted text from CV PDF
            model_id: DeepSeek model identifier (e.g., 'deepseek-chat')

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
            raise Exception(f"DeepSeek API error: {str(e)}")

    def test_connection(self) -> bool:
        """
        Test DeepSeek API connection.

        Returns:
            True if connection successful, False otherwise
        """
        try:
            # Try a minimal API call to verify connection
            self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[{"role": "user", "content": "test"}],
                max_tokens=1
            )
            return True
        except Exception:
            return False
