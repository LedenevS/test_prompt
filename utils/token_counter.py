"""Utility for calculating token usage costs based on API pricing."""

from typing import Dict, Optional


class TokenCounter:
    """
    Calculates costs for AI API usage based on token consumption.
    Pricing is configured per model in config.yaml.
    """

    @staticmethod
    def calculate_cost(
        input_tokens: int,
        output_tokens: int,
        input_cost_per_1m: float,
        output_cost_per_1m: float
    ) -> float:
        """
        Calculate the total cost based on token usage and pricing.

        Args:
            input_tokens: Number of input tokens used
            output_tokens: Number of output tokens used
            input_cost_per_1m: Cost per 1 million input tokens in USD
            output_cost_per_1m: Cost per 1 million output tokens in USD

        Returns:
            Total cost in USD
        """
        input_cost = (input_tokens / 1_000_000) * input_cost_per_1m
        output_cost = (output_tokens / 1_000_000) * output_cost_per_1m
        
        return input_cost + output_cost

    @staticmethod
    def get_model_pricing(
        config_loader,
        provider_key: str,
        model_id: str
    ) -> Optional[Dict[str, float]]:
        """
        Get pricing information for a specific model from config.

        Args:
            config_loader: ConfigLoader instance
            provider_key: Provider identifier (e.g., 'openai')
            model_id: Model identifier (e.g., 'gpt-4o')

        Returns:
            Dictionary with 'input_cost_per_1m' and 'output_cost_per_1m' keys,
            or None if pricing not found
        """
        try:
            providers = config_loader.config.get('providers', {})
            provider_config = providers.get(provider_key, {})
            models = provider_config.get('models', [])
            
            for model in models:
                if model.get('id') == model_id:
                    pricing = model.get('pricing', {})
                    if pricing:
                        return {
                            'input_cost_per_1m': pricing.get('input_cost_per_1m', 0.0),
                            'output_cost_per_1m': pricing.get('output_cost_per_1m', 0.0)
                        }
            
            return None
        
        except Exception:
            return None

    @staticmethod
    def calculate_cost_from_config(
        input_tokens: int,
        output_tokens: int,
        config_loader,
        provider_key: str,
        model_id: str
    ) -> float:
        """
        Calculate cost using pricing from config file.

        Args:
            input_tokens: Number of input tokens used
            output_tokens: Number of output tokens used
            config_loader: ConfigLoader instance
            provider_key: Provider identifier
            model_id: Model identifier

        Returns:
            Total cost in USD, or 0.0 if pricing not found
        """
        pricing = TokenCounter.get_model_pricing(
            config_loader,
            provider_key,
            model_id
        )
        
        if pricing:
            return TokenCounter.calculate_cost(
                input_tokens,
                output_tokens,
                pricing['input_cost_per_1m'],
                pricing['output_cost_per_1m']
            )
        
        return 0.0

    @staticmethod
    def format_token_info(
        input_tokens: int,
        output_tokens: int,
        total_cost: float
    ) -> str:
        """
        Format token usage information as a readable string.

        Args:
            input_tokens: Number of input tokens used
            output_tokens: Number of output tokens used
            total_cost: Total cost in USD

        Returns:
            Formatted string with token and cost information
        """
        total_tokens = input_tokens + output_tokens
        
        info = (
            f"Tokens: {total_tokens:,} "
            f"(input: {input_tokens:,}, output: {output_tokens:,}) | "
            f"Cost: ${total_cost:.6f}"
        )
        
        return info

