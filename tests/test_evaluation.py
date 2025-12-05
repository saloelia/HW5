"""
Unit tests for Evaluator class.
"""

import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.evaluation import Evaluator


class TestEvaluator:
    """Test suite for Evaluator."""

    def setup_method(self):
        """Set up test fixtures."""
        self.evaluator = Evaluator(case_sensitive=False)

    def test_initialization(self):
        """Test Evaluator initialization."""
        evaluator = Evaluator(case_sensitive=True)
        assert evaluator.case_sensitive is True

        evaluator2 = Evaluator(case_sensitive=False)
        assert evaluator2.case_sensitive is False

    def test_exact_match_accuracy_perfect(self):
        """Test exact match with perfect predictions."""
        predictions = ["Paris", "Berlin", "Tokyo"]
        ground_truth = ["Paris", "Berlin", "Tokyo"]

        accuracy = self.evaluator.exact_match_accuracy(predictions, ground_truth)
        assert accuracy == 1.0

    def test_exact_match_accuracy_zero(self):
        """Test exact match with no correct predictions."""
        predictions = ["Wrong1", "Wrong2", "Wrong3"]
        ground_truth = ["Paris", "Berlin", "Tokyo"]

        accuracy = self.evaluator.exact_match_accuracy(predictions, ground_truth)
        assert accuracy == 0.0

    def test_exact_match_accuracy_partial(self):
        """Test exact match with partial correctness."""
        predictions = ["Paris", "Wrong", "Tokyo"]
        ground_truth = ["Paris", "Berlin", "Tokyo"]

        accuracy = self.evaluator.exact_match_accuracy(predictions, ground_truth)
        assert accuracy == pytest.approx(2/3)

    def test_exact_match_case_insensitive(self):
        """Test case insensitive matching."""
        predictions = ["paris", "BERLIN", "Tokyo"]
        ground_truth = ["Paris", "Berlin", "tokyo"]

        accuracy = self.evaluator.exact_match_accuracy(predictions, ground_truth)
        assert accuracy == 1.0

    def test_exact_match_mismatched_lengths(self):
        """Test that mismatched lengths raise error."""
        predictions = ["Paris", "Berlin"]
        ground_truth = ["Paris", "Berlin", "Tokyo"]

        with pytest.raises(ValueError):
            self.evaluator.exact_match_accuracy(predictions, ground_truth)

    def test_exact_match_empty_lists(self):
        """Test with empty lists."""
        accuracy = self.evaluator.exact_match_accuracy([], [])
        assert accuracy == 0.0

    def test_contains_match_accuracy_perfect(self):
        """Test contains match with perfect predictions."""
        predictions = ["The capital is Paris", "It's Berlin", "Answer: Tokyo"]
        ground_truth = ["Paris", "Berlin", "Tokyo"]

        accuracy = self.evaluator.contains_match_accuracy(predictions, ground_truth)
        assert accuracy == 1.0

    def test_contains_match_accuracy_partial(self):
        """Test contains match with partial correctness."""
        predictions = ["Paris is the answer", "Wrong answer", "Tokyo works"]
        ground_truth = ["Paris", "Berlin", "Tokyo"]

        accuracy = self.evaluator.contains_match_accuracy(predictions, ground_truth)
        assert accuracy == pytest.approx(2/3)

    def test_calculate_metrics(self):
        """Test calculating multiple metrics."""
        predictions = ["Paris", "berlin city", "tokyo"]
        ground_truth = ["Paris", "Berlin", "Tokyo"]

        metrics = self.evaluator.calculate_metrics(predictions, ground_truth)

        assert 'exact_match_accuracy' in metrics
        assert 'contains_match_accuracy' in metrics
        assert 'num_samples' in metrics
        assert metrics['num_samples'] == 3

    def test_position_accuracy(self):
        """Test position-based accuracy calculation."""
        results = [
            {'prediction': 'Paris', 'answer': 'Paris', 'position': 'beginning'},
            {'prediction': 'Wrong', 'answer': 'Berlin', 'position': 'middle'},
            {'prediction': 'Tokyo', 'answer': 'Tokyo', 'position': 'end'},
            {'prediction': 'London', 'answer': 'London', 'position': 'beginning'},
        ]

        positions = ['beginning', 'middle', 'end']
        accuracies = self.evaluator.position_accuracy(results, positions)

        assert accuracies['beginning'] == 1.0  # 2/2 correct
        assert accuracies['middle'] == 0.0     # 0/1 correct
        assert accuracies['end'] == 1.0        # 1/1 correct

    def test_position_accuracy_empty(self):
        """Test position accuracy with no data."""
        results = []
        positions = ['beginning', 'middle', 'end']

        accuracies = self.evaluator.position_accuracy(results, positions)

        assert all(acc == 0.0 for acc in accuracies.values())

    def test_calculate_statistics(self):
        """Test statistical calculations."""
        values = [0.5, 0.6, 0.7, 0.8, 0.9]

        stats = self.evaluator.calculate_statistics(values)

        assert 'mean' in stats
        assert 'std' in stats
        assert 'min' in stats
        assert 'max' in stats
        assert 'median' in stats

        assert stats['mean'] == pytest.approx(0.7)
        assert stats['min'] == pytest.approx(0.5)
        assert stats['max'] == pytest.approx(0.9)
        assert stats['median'] == pytest.approx(0.7)

    def test_calculate_statistics_empty(self):
        """Test statistics with empty list."""
        stats = self.evaluator.calculate_statistics([])

        assert stats['mean'] == 0.0
        assert stats['std'] == 0.0
        assert stats['min'] == 0.0
        assert stats['max'] == 0.0
        assert stats['median'] == 0.0
