"""
Experiment modules for RAG research.

Contains three main experiments:
1. Baseline - Testing context window effects without RAG
2. Noise - Adding irrelevant information to test degradation
3. RAG - Implementing retrieval-augmented generation solution
"""

# Import experiment classes to make them available when using from src.experiments import *
from src.experiments.experiment1_baseline import Experiment1Baseline
from src.experiments.experiment2_noise import Experiment2Noise
from src.experiments.experiment3_rag import Experiment3RAG

__all__ = ['Experiment1Baseline', 'Experiment2Noise', 'Experiment3RAG']
