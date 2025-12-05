"""
Ollama LLM client for RAG experiments.

Provides a clean interface to interact with Ollama models,
handling prompt construction and response parsing.
"""

import ollama
from typing import Dict, Any, Optional, List
import time


class OllamaClient:
    """
    Building block for LLM inference using Ollama.

    Input Data:
    - prompt: str - The prompt to send to the model
    - context: str - Optional context information

    Output Data:
    - response: str - Model's generated response
    - metadata: Dict - Response metadata (tokens, time, etc.)

    Setup Data:
    - model: str (default: 'tinyllama')
    - temperature: float (default: 0.1)
    - max_tokens: int (default: 100)
    """

    def __init__(self,
                 model: str = 'tinyllama',
                 temperature: float = 0.1,
                 max_tokens: int = 100,
                 base_url: Optional[str] = None):
        """
        Initialize Ollama client.

        Args:
            model: Model name (e.g., 'tinyllama', 'mistral')
            temperature: Sampling temperature (0.0 to 1.0)
            max_tokens: Maximum tokens to generate
            base_url: Ollama API base URL
        """
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.base_url = base_url or 'http://localhost:11434'

        self._validate_config()

        # Configure client
        if base_url:
            self.client = ollama.Client(host=base_url)
        else:
            self.client = ollama.Client()

    def _validate_config(self):
        """Validate configuration parameters."""
        if self.temperature < 0.0 or self.temperature > 1.0:
            raise ValueError("temperature must be between 0.0 and 1.0")
        if self.max_tokens <= 0:
            raise ValueError("max_tokens must be positive")
        if not self.model:
            raise ValueError("model must be specified")

    def generate(self,
                 prompt: str,
                 context: Optional[str] = None,
                 system_prompt: Optional[str] = None) -> Dict[str, Any]:
        """
        Generate response from LLM.

        Args:
            prompt: The question or prompt
            context: Optional context information
            system_prompt: Optional system prompt

        Returns:
            Dictionary with 'response', 'tokens', 'duration' keys

        Raises:
            ValueError: If prompt is empty
            RuntimeError: If model generation fails
        """
        # Input validation
        if not prompt or not prompt.strip():
            raise ValueError("prompt cannot be empty")

        # Construct full prompt
        if context:
            full_prompt = f"Context:\n{context}\n\nQuestion: {prompt}\n\nAnswer:"
        else:
            full_prompt = prompt

        try:
            start_time = time.time()

            # Generate response
            response = self.client.generate(
                model=self.model,
                prompt=full_prompt,
                system=system_prompt,
                options={
                    'temperature': self.temperature,
                    'num_predict': self.max_tokens,
                }
            )

            duration = time.time() - start_time

            # Extract response
            return {
                'response': response['response'].strip(),
                'prompt_tokens': response.get('prompt_eval_count', 0),
                'completion_tokens': response.get('eval_count', 0),
                'total_tokens': response.get('prompt_eval_count', 0) + response.get('eval_count', 0),
                'duration': duration,
                'model': self.model,
            }

        except Exception as e:
            raise RuntimeError(f"Model generation failed: {str(e)}")

    def embed(self, text: str) -> List[float]:
        """
        Generate embeddings for text.

        Args:
            text: Text to embed

        Returns:
            Embedding vector

        Raises:
            ValueError: If text is empty
            RuntimeError: If embedding generation fails
        """
        # Input validation
        if not text or not text.strip():
            raise ValueError("text cannot be empty")

        try:
            response = self.client.embeddings(
                model=self.model,
                prompt=text
            )
            return response['embedding']

        except Exception as e:
            raise RuntimeError(f"Embedding generation failed: {str(e)}")

    def batch_generate(self,
                       prompts: List[str],
                       contexts: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Generate responses for multiple prompts.

        Args:
            prompts: List of prompts
            contexts: Optional list of contexts (must match prompts length)

        Returns:
            List of response dictionaries
        """
        # Input validation
        if not prompts:
            raise ValueError("prompts list cannot be empty")

        if contexts and len(contexts) != len(prompts):
            raise ValueError("contexts must match prompts length")

        results = []
        for i, prompt in enumerate(prompts):
            context = contexts[i] if contexts else None
            result = self.generate(prompt, context)
            results.append(result)

        return results

    def is_available(self) -> bool:
        """
        Check if Ollama service is available.

        Returns:
            True if service is reachable, False otherwise
        """
        try:
            self.client.list()
            return True
        except Exception:
            return False

    def pull_model(self):
        """Pull the model if not already downloaded."""
        try:
            self.client.pull(self.model)
        except Exception as e:
            raise RuntimeError(f"Failed to pull model {self.model}: {str(e)}")
