"""
Unit tests for DataGenerator class.
"""

import pytest
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.data_generator import DataGenerator


class TestDataGenerator:
    """Test suite for DataGenerator."""

    def setup_method(self):
        """Set up test fixtures."""
        self.generator = DataGenerator(seed=42)

    def test_initialization(self):
        """Test DataGenerator initialization."""
        generator = DataGenerator(seed=123)
        assert generator.seed == 123

    def test_invalid_seed(self):
        """Test that negative seed raises error."""
        with pytest.raises(ValueError):
            DataGenerator(seed=-1)

    def test_generate_facts_valid(self):
        """Test generating valid facts."""
        facts = self.generator.generate_facts(10)

        assert len(facts) == 10
        assert all('text' in f for f in facts)
        assert all('question' in f for f in facts)
        assert all('answer' in f for f in facts)
        assert all('type' in f for f in facts)

    def test_generate_facts_invalid_count(self):
        """Test that invalid fact count raises error."""
        with pytest.raises(ValueError):
            self.generator.generate_facts(0)

        with pytest.raises(ValueError):
            self.generator.generate_facts(-5)

        with pytest.raises(ValueError):
            self.generator.generate_facts(101)

    def test_generate_facts_deterministic(self):
        """Test that same seed produces same facts."""
        gen1 = DataGenerator(seed=42)
        gen2 = DataGenerator(seed=42)

        facts1 = gen1.generate_facts(5)
        facts2 = gen2.generate_facts(5)

        assert facts1 == facts2

    def test_generate_noise_valid(self):
        """Test generating valid noise documents."""
        noise = self.generator.generate_noise(10, length=50)

        assert len(noise) == 10
        assert all(isinstance(n, str) for n in noise)
        assert all(len(n) > 0 for n in noise)

    def test_generate_noise_invalid(self):
        """Test that invalid noise parameters raise errors."""
        with pytest.raises(ValueError):
            self.generator.generate_noise(-1, 100)

        with pytest.raises(ValueError):
            self.generator.generate_noise(10, 0)

    def test_create_context_beginning(self):
        """Test creating context with fact at beginning."""
        facts = self.generator.generate_facts(5)
        context = self.generator.create_context(facts, 'beginning', 0)

        assert isinstance(context, str)
        assert facts[0]['text'] in context
        # Fact should appear early in context
        position = context.find(facts[0]['text'])
        assert position < len(context) / 3

    def test_create_context_middle(self):
        """Test creating context with fact in middle."""
        facts = self.generator.generate_facts(5)
        context = self.generator.create_context(facts, 'middle', 2)

        assert isinstance(context, str)
        assert facts[2]['text'] in context

    def test_create_context_end(self):
        """Test creating context with fact at end."""
        facts = self.generator.generate_facts(5)
        context = self.generator.create_context(facts, 'end', 4)

        assert isinstance(context, str)
        assert facts[4]['text'] in context
        # Fact should appear late in context
        position = context.find(facts[4]['text'])
        assert position > len(context) * 2 / 3

    def test_create_context_invalid_position(self):
        """Test that invalid position raises error."""
        facts = self.generator.generate_facts(5)

        with pytest.raises(ValueError):
            self.generator.create_context(facts, 'invalid', 0)

    def test_create_context_invalid_fact_id(self):
        """Test that invalid fact ID raises error."""
        facts = self.generator.generate_facts(5)

        with pytest.raises(ValueError):
            self.generator.create_context(facts, 'beginning', 999)

    def test_create_context_with_noise(self):
        """Test creating context with noise documents."""
        facts = self.generator.generate_facts(5)
        noise = self.generator.generate_noise(10, 50)

        context = self.generator.create_context(facts, 'middle', 2, noise_docs=noise)

        assert isinstance(context, str)
        assert facts[2]['text'] in context
        # Context should be longer with noise
        context_without_noise = self.generator.create_context(facts, 'middle', 2)
        assert len(context) > len(context_without_noise)

    def test_fact_types(self):
        """Test that different fact types are generated."""
        facts = self.generator.generate_facts(20)
        types = set(f['type'] for f in facts)

        # Should have multiple types
        assert len(types) >= 3
        assert 'capital' in types or 'population' in types or 'birth' in types
