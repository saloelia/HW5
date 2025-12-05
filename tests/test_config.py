"""
Unit tests for Config class.
"""

import pytest
import sys
from pathlib import Path
import tempfile
import yaml

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config.config_loader import Config, load_config


class TestConfig:
    """Test suite for Config loader."""

    def test_load_default_config(self):
        """Test loading default configuration."""
        config = load_config()

        assert config is not None
        assert config.ollama_model is not None
        assert config.embedding_model is not None

    def test_get_experiment_config(self):
        """Test getting experiment-specific configuration."""
        config = load_config()

        exp1 = config.get_experiment_config(1)
        assert 'name' in exp1
        assert 'num_facts' in exp1

        exp2 = config.get_experiment_config(2)
        assert 'name' in exp2

        exp3 = config.get_experiment_config(3)
        assert 'name' in exp3

    def test_get_invalid_experiment(self):
        """Test that invalid experiment number raises error."""
        config = load_config()

        with pytest.raises(ValueError):
            config.get_experiment_config(99)

    def test_get_nested_value(self):
        """Test getting nested configuration values."""
        config = load_config()

        llm_model = config.get('llm.model')
        assert llm_model is not None

        temperature = config.get('llm.temperature')
        assert temperature is not None

    def test_get_with_default(self):
        """Test getting value with default fallback."""
        config = load_config()

        value = config.get('nonexistent.key', 'default_value')
        assert value == 'default_value'

    def test_properties(self):
        """Test configuration properties."""
        config = load_config()

        assert isinstance(config.ollama_base_url, str)
        assert isinstance(config.ollama_model, str)
        assert isinstance(config.embedding_model, str)
        assert isinstance(config.vector_db_type, str)
        assert isinstance(config.random_seed, int)
