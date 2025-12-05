"""
Evaluation metrics for RAG experiments.

Provides functions to measure accuracy, precision, and other
performance metrics for experiment results.
"""

from typing import List, Dict, Any
import numpy as np
from collections import Counter


class Evaluator:
    """
    Building block for evaluating experiment results.

    Input Data:
    - predictions: List[str] - Model predictions
    - ground_truth: List[str] - Correct answers

    Output Data:
    - metrics: Dict[str, float] - Accuracy, precision, recall, F1

    Setup Data:
    - case_sensitive: bool (default: False)
    """

    def __init__(self, case_sensitive: bool = False):
        """
        Initialize evaluator.

        Args:
            case_sensitive: Whether to perform case-sensitive matching
        """
        self.case_sensitive = case_sensitive

    def exact_match_accuracy(self,
                             predictions: List[str],
                             ground_truth: List[str]) -> float:
        """
        Calculate exact match accuracy.

        Args:
            predictions: List of predicted answers
            ground_truth: List of correct answers

        Returns:
            Accuracy score (0.0 to 1.0)

        Raises:
            ValueError: If lists have different lengths
        """
        # Input validation
        if len(predictions) != len(ground_truth):
            raise ValueError("predictions and ground_truth must have same length")

        if len(predictions) == 0:
            return 0.0

        # Normalize if not case sensitive
        if not self.case_sensitive:
            predictions = [p.lower().strip() for p in predictions]
            ground_truth = [g.lower().strip() for g in ground_truth]

        # Calculate matches
        matches = sum(1 for p, g in zip(predictions, ground_truth) if p == g)
        accuracy = matches / len(predictions)

        return accuracy

    def contains_match_accuracy(self,
                                predictions: List[str],
                                ground_truth: List[str]) -> float:
        """
        Calculate accuracy allowing partial matches.

        Answer is correct if ground truth is contained in prediction.

        Args:
            predictions: List of predicted answers
            ground_truth: List of correct answers

        Returns:
            Accuracy score (0.0 to 1.0)
        """
        # Input validation
        if len(predictions) != len(ground_truth):
            raise ValueError("predictions and ground_truth must have same length")

        if len(predictions) == 0:
            return 0.0

        # Normalize if not case sensitive
        if not self.case_sensitive:
            predictions = [p.lower().strip() for p in predictions]
            ground_truth = [g.lower().strip() for g in ground_truth]

        # Calculate matches
        matches = sum(1 for p, g in zip(predictions, ground_truth) if g in p)
        accuracy = matches / len(predictions)

        return accuracy

    def calculate_metrics(self,
                         predictions: List[str],
                         ground_truth: List[str]) -> Dict[str, float]:
        """
        Calculate multiple evaluation metrics.

        Args:
            predictions: List of predicted answers
            ground_truth: List of correct answers

        Returns:
            Dictionary with various metrics
        """
        exact_acc = self.exact_match_accuracy(predictions, ground_truth)
        contains_acc = self.contains_match_accuracy(predictions, ground_truth)

        return {
            'exact_match_accuracy': exact_acc,
            'contains_match_accuracy': contains_acc,
            'num_samples': len(predictions),
        }

    def position_accuracy(self,
                         results: List[Dict[str, Any]],
                         positions: List[str]) -> Dict[str, float]:
        """
        Calculate accuracy breakdown by position.

        Args:
            results: List of result dictionaries with 'prediction', 'answer', 'position'
            positions: List of position labels to analyze

        Returns:
            Dictionary mapping position to accuracy
        """
        position_results = {pos: {'correct': 0, 'total': 0} for pos in positions}

        for result in results:
            pos = result.get('position')
            if pos in position_results:
                prediction = result.get('prediction', '')
                answer = result.get('answer', '')

                # Normalize
                if not self.case_sensitive:
                    prediction = prediction.lower().strip()
                    answer = answer.lower().strip()

                # Check if correct
                is_correct = answer in prediction
                position_results[pos]['total'] += 1
                if is_correct:
                    position_results[pos]['correct'] += 1

        # Calculate accuracies
        accuracies = {}
        for pos, counts in position_results.items():
            if counts['total'] > 0:
                accuracies[pos] = counts['correct'] / counts['total']
            else:
                accuracies[pos] = 0.0

        return accuracies

    def calculate_statistics(self, values: List[float]) -> Dict[str, float]:
        """
        Calculate statistical measures.

        Args:
            values: List of numeric values

        Returns:
            Dictionary with mean, std, min, max, median
        """
        if not values:
            return {
                'mean': 0.0,
                'std': 0.0,
                'min': 0.0,
                'max': 0.0,
                'median': 0.0,
            }

        return {
            'mean': float(np.mean(values)),
            'std': float(np.std(values)),
            'min': float(np.min(values)),
            'max': float(np.max(values)),
            'median': float(np.median(values)),
        }
