"""
Visualization utilities for RAG experiment results.

Provides functions to create charts, plots, and visualizations
for analyzing experiment outcomes.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from typing import Dict, List, Any
from pathlib import Path


class Visualizer:
    """
    Building block for creating visualizations.

    Input Data:
    - data: Dict or List - Data to visualize
    - labels: List[str] - Labels for data points

    Output Data:
    - figure: matplotlib.Figure - Generated plot

    Setup Data:
    - style: str (default: 'seaborn')
    - figsize: Tuple[int, int] (default: (10, 6))
    """

    def __init__(self, style: str = 'seaborn-v0_8', figsize: tuple = (10, 6)):
        """
        Initialize visualizer.

        Args:
            style: Matplotlib style
            figsize: Default figure size (width, height)
        """
        self.style = style
        self.figsize = figsize
        plt.style.use(style)
        sns.set_palette("husl")

    def plot_position_accuracy(self,
                               position_accuracies: Dict[str, float],
                               title: str = "Accuracy by Position",
                               output_path: str = None):
        """
        Create bar chart of accuracy by position.

        Args:
            position_accuracies: Dictionary mapping position to accuracy
            title: Plot title
            output_path: Optional path to save figure
        """
        fig, ax = plt.subplots(figsize=self.figsize)

        positions = list(position_accuracies.keys())
        accuracies = list(position_accuracies.values())

        bars = ax.bar(positions, accuracies, color=['#2ecc71', '#3498db', '#e74c3c'])
        ax.set_ylabel('Accuracy', fontsize=12)
        ax.set_xlabel('Position', fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_ylim(0, 1.0)
        ax.grid(axis='y', alpha=0.3)

        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}',
                   ha='center', va='bottom', fontsize=10)

        plt.tight_layout()

        if output_path:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_path, dpi=300, bbox_inches='tight')

        return fig

    def plot_comparison(self,
                       experiment_results: Dict[str, float],
                       title: str = "Experiment Comparison",
                       output_path: str = None):
        """
        Create bar chart comparing experiments.

        Args:
            experiment_results: Dictionary mapping experiment name to accuracy
            title: Plot title
            output_path: Optional path to save figure
        """
        fig, ax = plt.subplots(figsize=self.figsize)

        experiments = list(experiment_results.keys())
        accuracies = list(experiment_results.values())

        bars = ax.bar(experiments, accuracies)
        ax.set_ylabel('Accuracy', fontsize=12)
        ax.set_xlabel('Experiment', fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_ylim(0, 1.0)
        ax.grid(axis='y', alpha=0.3)

        # Add value labels
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{height:.2f}',
                   ha='center', va='bottom', fontsize=10)

        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()

        if output_path:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_path, dpi=300, bbox_inches='tight')

        return fig

    def plot_parameter_sensitivity(self,
                                   parameter_values: List[Any],
                                   accuracies: List[float],
                                   parameter_name: str,
                                   title: str = None,
                                   output_path: str = None):
        """
        Create line plot for parameter sensitivity analysis.

        Args:
            parameter_values: List of parameter values tested
            accuracies: List of corresponding accuracies
            parameter_name: Name of the parameter
            title: Plot title
            output_path: Optional path to save figure
        """
        if title is None:
            title = f"Sensitivity to {parameter_name}"

        fig, ax = plt.subplots(figsize=self.figsize)

        ax.plot(parameter_values, accuracies, marker='o', linewidth=2, markersize=8)
        ax.set_ylabel('Accuracy', fontsize=12)
        ax.set_xlabel(parameter_name, fontsize=12)
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 1.0)

        plt.tight_layout()

        if output_path:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_path, dpi=300, bbox_inches='tight')

        return fig

    def plot_heatmap(self,
                    data: np.ndarray,
                    x_labels: List[str],
                    y_labels: List[str],
                    title: str = "Heatmap",
                    output_path: str = None):
        """
        Create heatmap visualization.

        Args:
            data: 2D array of values
            x_labels: Labels for x-axis
            y_labels: Labels for y-axis
            title: Plot title
            output_path: Optional path to save figure
        """
        fig, ax = plt.subplots(figsize=self.figsize)

        sns.heatmap(data, annot=True, fmt='.2f', cmap='YlOrRd',
                   xticklabels=x_labels, yticklabels=y_labels,
                   vmin=0, vmax=1, ax=ax)

        ax.set_title(title, fontsize=14, fontweight='bold')
        plt.tight_layout()

        if output_path:
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            plt.savefig(output_path, dpi=300, bbox_inches='tight')

        return fig

    def close_all(self):
        """Close all open figures."""
        plt.close('all')
