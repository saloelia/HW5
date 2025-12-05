"""
Experiment 2: Adding Noise

Tests how irrelevant information affects model performance by adding
noise documents to the context along with relevant facts.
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


class Experiment2Noise:
    """
    Experiment 2: Testing noise and irrelevance effects.

    This experiment adds irrelevant noise documents to measure how
    they affect the model's ability to find relevant information.
    """

    def __init__(self, config_path: str = None):
        """
        Initialize experiment.

        Args:
            config_path: Path to configuration file
        """
        self.config = load_config(config_path)
        self.exp_config = self.config.get_experiment_config(2)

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
        self.noise_docs = []

    def setup(self):
        """Set up experiment data and environment."""
        print("=" * 60)
        print("Experiment 2: Adding Noise")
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

        # Generate noise documents
        num_noise = self.exp_config.get('num_noise_docs', 50)
        noise_length = self.exp_config.get('noise_length', 100)
        print(f"🔊 Generating {num_noise} noise documents ({noise_length} words each)...")
        self.noise_docs = self.data_generator.generate_noise(num_noise, noise_length)

        # Save to files
        output_dir = Path(self.exp_config.get('output_dir', './results/experiment2'))
        output_dir.mkdir(parents=True, exist_ok=True)

        facts_file = output_dir / 'facts.json'
        self.data_generator.save_to_file(self.facts, str(facts_file))

        noise_file = output_dir / 'noise.json'
        with open(noise_file, 'w') as f:
            json.dump(self.noise_docs, f, indent=2)

        print(f"✓ Facts saved to {facts_file}")
        print(f"✓ Noise saved to {noise_file}")

        return True

    def run(self):
        """Execute the experiment."""
        num_runs = self.exp_config.get('num_runs', 5)

        print(f"\n🧪 Running experiment with {num_runs} runs...")
        print(f"Signal-to-noise ratio: {len(self.facts)} facts / {len(self.noise_docs)} noise docs")

        # Test each fact with noise
        for fact in tqdm(self.facts, desc="Testing facts with noise"):
            for run in range(num_runs):
                result = self._test_fact_with_noise(fact, run)
                self.results.append(result)

        print(f"\n✓ Completed {len(self.results)} tests")

    def _test_fact_with_noise(self,
                              target_fact: Dict[str, str],
                              run_num: int) -> Dict[str, Any]:
        """
        Test retrieving a fact with noise documents present.

        Args:
            target_fact: The fact to retrieve
            run_num: Run number for this test

        Returns:
            Dictionary with test results
        """
        # Create context with fact in middle position and add noise
        context = self.data_generator.create_context(
            self.facts,
            'middle',  # Put fact in middle (hardest position)
            target_fact['id'],
            noise_docs=self.noise_docs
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
            'run': run_num,
            'correct': is_correct,
            'context_length': len(context.split()),
            'num_noise_docs': len(self.noise_docs),
            'response_tokens': response['total_tokens'],
            'duration': response['duration'],
        }

    def analyze(self):
        """Analyze experiment results."""
        print("\n" + "=" * 60)
        print("ANALYSIS")
        print("=" * 60)

        # Overall accuracy with noise
        correct_count = sum(1 for r in self.results if r['correct'])
        total_count = len(self.results)
        accuracy_with_noise = correct_count / total_count if total_count > 0 else 0

        print(f"\n📊 Accuracy with Noise: {accuracy_with_noise:.2%}")
        print(f"   Correct: {correct_count}/{total_count}")
        print(f"   Average context length: {sum(r['context_length'] for r in self.results) / len(self.results):.0f} words")

        # Save numerical results
        output_dir = Path(self.exp_config.get('output_dir', './results/experiment2'))
        results_file = output_dir / 'results.json'
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\n💾 Results saved to {results_file}")

        # Summary
        summary = {
            'experiment': 'Experiment 2: Adding Noise',
            'accuracy_with_noise': accuracy_with_noise,
            'total_tests': total_count,
            'num_facts': len(self.facts),
            'num_noise_docs': len(self.noise_docs),
            'num_runs': self.exp_config.get('num_runs', 5),
            'avg_context_length': sum(r['context_length'] for r in self.results) / len(self.results),
        }

        summary_file = output_dir / 'summary.json'
        with open(summary_file, 'w') as f:
            json.dump(summary, f, indent=2)
        print(f"   ✓ Summary saved to {summary_file}")

        return summary

    def run_full_experiment(self):
        """Run complete experiment pipeline."""
        if not self.setup():
            print("\n❌ Experiment setup failed. Exiting.")
            return None

        self.run()
        summary = self.analyze()

        print("\n" + "=" * 60)
        print("✅ Experiment 2 Complete!")
        print("=" * 60)

        return summary


def main():
    """Main entry point."""
    experiment = Experiment2Noise()
    experiment.run_full_experiment()


if __name__ == '__main__':
    main()
