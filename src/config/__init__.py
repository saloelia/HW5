"""
Configuration management for RAG research experiments.

Handles loading and validation of experiment configurations from
environment variables and YAML files.
"""

from src.config.config_loader import Config, load_config

__all__ = ['Config', 'load_config']
