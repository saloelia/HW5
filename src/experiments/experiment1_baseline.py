"""
Experiment 1: Baseline without RAG

Tests the "lost in the middle" phenomenon by placing facts at different
positions (beginning, middle, end) in the context and measuring retrieval accuracy.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.data_generator import DataGenerator
from src.utils.llm_client import OllamaClient
from src.utils.evaluation import Evaluator
from src.utils.visualization import Visualizer
from src.config.config_loader import load_config
import json
from tqdm import tqdm
from typing import List, Dict, Any


class Experiment1Baseline:
    """
    Experiment 1: Testing context window effects without RAG.

    This experiment demonstrates the "lost in the middle" phenomenon where
    LLMs struggle to retrieve information from the middle of long contexts.
    """

    def __init__(self, config_path: str = None):
        """
        Initialize experiment.

        Args:
            config_path: Path to configuration file
        """
        self.config = load_config(config_path)
        self.exp_config = self.config.get_experiment_config(1)

        # Initialize components
        self.data_generator = DataGenerator(seed=self.config.random_seed)
        self.llm_client = OllamaClient(
            model=self.config.ollama_model,
            temperature=self.config.get('llm.temperature', 0.1),
            max_tokens=self.config.get('llm.max_tokens', 100)
        )
        self.evaluator = Evaluator(case_sensitive=False)
        self.visualizer = Visualizer()

        # Results storage
        self.results = []
        self.facts = []

    def setup(self):
        """Set up experiment data and environment."""
        print("=" * 60)
        print("Experiment 1: Baseline without RAG")
        print("=" * 60)

        # Check if Ollama is available
        if not self.llm_client.is_available():
            print("⚠️  Warning: Ollama service not available at " + self.config.ollama_base_url)
            print("Please start Ollama before running the experiment.")
            return False

        # Generate synthetic facts
        num_facts = self.exp_config.get('num_facts', 20)
        print(f"\n📝 Generating {num_facts} synthetic facts...")
        self.facts = self.data_generator.generate_facts(num_facts)

        # Save facts to file
        output_dir = Path(self.exp_config.get('output_dir', './results/experiment1'))
        output_dir.mkdir(parents=True, exist_ok=True)
        facts_file = output_dir / 'facts.json'
        self.data_generator.save_to_file(self.facts, str(facts_file))
        print(f"✓ Facts saved to {facts_file}")

        return True

    def run(self):
        """Execute the experiment."""
        positions = self.exp_config.get('positions', ['beginning', 'middle', 'end'])
        num_runs = self.exp_config.get('num_runs', 5)

        print(f"\n🧪 Running experiment with {num_runs} runs per position...")
        print(f"Positions to test: {', '.join(positions)}")

        # Test each fact at each position
        for fact in tqdm(self.facts, desc="Testing facts"):
            for position in positions:
                for run in range(num_runs):
                    result = self._test_fact_at_position(fact, position, run)
                    self.results.append(result)

        print(f"\n✓ Completed {len(self.results)} tests")

    def _test_fact_at_position(self,
                               target_fact: Dict[str, str],
                               position: str,
                               run_num: int) -> Dict[str, Any]:
        """
        Test retrieving a fact at a specific position.

        Args:
            target_fact: The fact to retrieve
            position: Position in context ('beginning', 'middle', 'end')
            run_num: Run number for this test

        Returns:
            Dictionary with test results
        """
        # Create context with fact at specified position
        context = self.data_generator.create_context(
            self.facts,
            position,
            target_fact['id']
        )

        # Ask the question
        question = target_fact['question']
        response = self.llm_client.generate(question, context)

        # Check if answer is correct
        prediction = response['response']
        answer = target_fact['answer']

        # Normalize for comparison
        is_correct = answer.lower() in prediction.lower()

        return {
            'fact_id': target_fact['id'],
            'question': question,
            'answer': answer,
            'prediction': prediction,
            'position': position,
            'run': run_num,
            'correct': is_correct,
            'context_length': len(context.split()),
            'response_tokens': response['total_tokens'],
            'duration': response['duration'],
        }

    def analyze(self):
        """Analyze experiment results."""
        print("\n" + "=" * 60)
        print("ANALYSIS")
        print("=" * 60)

        # Overall accuracy
        correct_count = sum(1 for r in self.results if r['correct'])
        total_count = len(self.results)
        overall_accuracy = correct_count / total_count if total_count > 0 else 0

        print(f"\n📊 Overall Accuracy: {overall_accuracy:.2%}")
        print(f"   Correct: {correct_count}/{total_count}")

        # Accuracy by position
        print("\n📍 Accuracy by Position:")
        position_accuracies = self.evaluator.position_accuracy(
            self.results,
            self.exp_config.get('positions', ['beginning', 'middle', 'end'])
        )

        for position, accuracy in position_accuracies.items():
            print(f"   {position.capitalize()}: {accuracy:.2%}")

        # Save numerical results
        output_dir = Path(self.exp_config.get('output_dir', './results/experiment1'))
        results_file = output_dir / 'results.json'
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\n💾 Results saved to {results_file}")

        # Create visualizations
        print("\n📈 Creating visualizations...")

        # Position accuracy chart
        fig1 = self.visualizer.plot_position_accuracy(
            position_accuracies,
            title="Experiment 1: Accuracy by Position (No RAG)",
            output_path=str(output_dir / 'position_accuracy.png')
        )
        print(f"   ✓ Position accuracy chart saved")

        # Summary
        summary = {
            'experiment': 'Experiment 1: Baseline without RAG',
            'overall_accuracy': overall_accuracy,
            'position_accuracies': position_accuracies,
            'total_tests': total_count,
            'num_facts': len(self.facts),
            'num_runs': self.exp_config.get('num_runs', 5),
        }

        summary_file = output_dir / 'summary.json'
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        print(f"   ✓ Summary saved to {summary_file}")

        self.visualizer.close_all()

        return summary

    def run_full_experiment(self):
        """Run complete experiment pipeline."""
        if not self.setup():
            print("\n❌ Experiment setup failed. Exiting.")
            return None

        self.run()
        summary = self.analyze()

        print("\n" + "=" * 60)
        print("✅ Experiment 1 Complete!")
        print("=" * 60)

        return summary


def main():
    """Main entry point."""
    experiment = Experiment1Baseline()
    experiment.run_full_experiment()


if __name__ == '__main__':
    main()
