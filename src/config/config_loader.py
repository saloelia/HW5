"""
Configuration loader for RAG research experiments.

Loads configuration from environment variables and YAML files,
providing a centralized configuration management system.
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dotenv import load_dotenv


class Config:
    """
    Configuration manager for RAG experiments.

    Loads configuration from .env file and config.yaml, providing
    easy access to all experiment parameters.
    """

    def __init__(self, config_path: Optional[str] = None, env_path: Optional[str] = None):
        """
        Initialize configuration.

        Args:
            config_path: Path to YAML configuration file
            env_path: Path to .env file
        """
        # Load environment variables
        if env_path:
            load_dotenv(env_path)
        else:
            load_dotenv()  # Load from .env in current directory

        # Load YAML configuration
        if config_path is None:
            config_path = Path(__file__).parent.parent.parent / "config" / "config.yaml"

        with open(config_path, 'r') as f:
            self._config = yaml.safe_load(f)

        self._validate_config()

    def _validate_config(self):
        """Validate configuration has required fields."""
        required_sections = ['experiment1', 'experiment2', 'experiment3', 'llm', 'embeddings']
        for section in required_sections:
            if section not in self._config:
                raise ValueError(f"Missing required configuration section: {section}")

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by key.

        Args:
            key: Configuration key (supports dot notation, e.g., 'llm.model')
            default: Default value if key not found

        Returns:
            Configuration value
        """
        keys = key.split('.')
        value = self._config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default

        return value

    def get_env(self, key: str, default: str = "") -> str:
        """
        Get environment variable.

        Args:
            key: Environment variable name
            default: Default value if not found

        Returns:
            Environment variable value
        """
        return os.environ.get(key, default)

    @property
    def ollama_base_url(self) -> str:
        """Get Ollama base URL."""
        return self.get_env('OLLAMA_BASE_URL', 'http://localhost:11434')

    @property
    def ollama_model(self) -> str:
        """Get Ollama model name."""
        return self.get_env('OLLAMA_MODEL', self.get('llm.model', 'tinyllama'))

    @property
    def embedding_model(self) -> str:
        """Get embedding model name."""
        return self.get_env('EMBEDDING_MODEL', self.get('embeddings.model', 'nomic-embed-text'))

    @property
    def vector_db_type(self) -> str:
        """Get vector database type."""
        return self.get_env('VECTOR_DB_TYPE', 'chroma')

    @property
    def random_seed(self) -> int:
        """Get random seed for reproducibility."""
        return int(self.get_env('RANDOM_SEED', '42'))

    def get_experiment_config(self, experiment_num: int) -> Dict[str, Any]:
        """
        Get configuration for specific experiment.

        Args:
            experiment_num: Experiment number (1, 2, or 3)

        Returns:
            Experiment configuration dictionary
        """
        exp_key = f"experiment{experiment_num}"
        config = self.get(exp_key, {})
        if not config:
            raise ValueError(f"No configuration found for {exp_key}")
        return config


def load_config(config_path: Optional[str] = None, env_path: Optional[str] = None) -> Config:
    """
    Load configuration.

    Args:
        config_path: Path to YAML configuration file
        env_path: Path to .env file

    Returns:
        Config instance
    """
    return Config(config_path, env_path)
