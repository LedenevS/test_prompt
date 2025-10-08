"""Configuration loader for AI providers and models."""

import yaml
from pathlib import Path
from typing import Dict, List, Any


class ConfigLoader:
    """Loads and manages application configuration from YAML file."""

    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize configuration loader.

        Args:
            config_path: Path to the configuration YAML file
        """
        self.config_path = Path(config_path)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        """
        Load configuration from YAML file.

        Returns:
            Dictionary containing configuration data

        Raises:
            FileNotFoundError: If config file doesn't exist
            yaml.YAMLError: If config file is invalid
        """
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")

        with open(self.config_path, 'r', encoding='utf-8') as file:
            return yaml.safe_load(file)

    def get_providers(self) -> Dict[str, Dict[str, Any]]:
        """
        Get all available AI providers.

        Returns:
            Dictionary of provider configurations
        """
        return self.config.get('providers', {})

    def get_enabled_providers(self) -> Dict[str, Dict[str, Any]]:
        """
        Get only enabled AI providers.

        Returns:
            Dictionary of enabled provider configurations
        """
        providers = self.get_providers()
        return {
            key: value for key, value in providers.items()
            if value.get('enabled', False)
        }

    def get_provider_models(self, provider_key: str) -> List[Dict[str, Any]]:
        """
        Get models for a specific provider.

        Args:
            provider_key: Key identifying the provider (e.g., 'openai', 'google')

        Returns:
            List of model configurations for the provider
        """
        providers = self.get_providers()
        provider = providers.get(provider_key, {})
        return provider.get('models', [])

    def get_app_config(self) -> Dict[str, Any]:
        """
        Get application-specific configuration.

        Returns:
            Dictionary containing app settings
        """
        return self.config.get('app', {})
