"""Google AI provider implementation."""

import google.generativeai as genai
from .base_provider import BaseAIProvider, AIResponse


class GoogleAIProvider(BaseAIProvider):
    """Google AI (Gemini) provider implementation."""

    def __init__(self, api_key: str):
        """
        Initialize Google AI provider.

        Args:
            api_key: Google AI API key
        """
        super().__init__(api_key)
        genai.configure(api_key=self.api_key)

    def generate_response(
        self,
        prompt: str,
        cv_text: str,
        model_id: str
    ) -> AIResponse:
        """
        Generate a response using Google's Gemini API.

        Args:
            prompt: User's prompt/question
            cv_text: Extracted text from CV PDF
            model_id: Gemini model identifier (e.g., 'gemini-1.5-pro')

        Returns:
            AIResponse object containing content and token usage

        Raises:
            Exception: If API call fails
        """
        try:
            model = genai.GenerativeModel(model_id)
            
            full_prompt = f"""
You are an expert CV/Resume analyzer. Analyze the provided CV and answer the user's questions accurately.

CV Content:
{cv_text}

User's Question/Request:
{prompt}
"""
            
            response = model.generate_content(full_prompt)
            
            content = response.text
            
            # Extract token usage from response metadata
            input_tokens = 0
            output_tokens = 0
            
            if hasattr(response, 'usage_metadata'):
                input_tokens = response.usage_metadata.prompt_token_count
                output_tokens = response.usage_metadata.candidates_token_count
            
            return AIResponse(
                content=content,
                input_tokens=input_tokens,
                output_tokens=output_tokens,
                model_id=model_id
            )
        
        except Exception as e:
            raise Exception(f"Google AI API error: {str(e)}")

    def test_connection(self) -> bool:
        """
        Test Google AI API connection.

        Returns:
            True if connection successful, False otherwise
        """
        try:
            models = genai.list_models()
            return len(list(models)) > 0
        except Exception:
            return False
