#!/usr/bin/env python3
"""
Run all RAG experiments in sequence.

This script executes all three experiments and generates a final comparison report.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.experiments.experiment1_baseline import Experiment1Baseline
from src.experiments.experiment2_noise import Experiment2Noise
from src.experiments.experiment3_rag import Experiment3RAG
import json


def main():
    """Run all experiments and generate final report."""
    print("=" * 70)
    print("  RAG RESEARCH: LOST IN THE MIDDLE INVESTIGATION")
    print("  Running All Experiments")
    print("=" * 70)

    results = {}

    # Run Experiment 1
    print("\n" + "=" * 70)
    print("STARTING EXPERIMENT 1: BASELINE WITHOUT RAG")
    print("=" * 70)
    try:
        exp1 = Experiment1Baseline()
        summary1 = exp1.run_full_experiment()
        results['experiment1'] = summary1
        print("\n✅ Experiment 1 completed successfully!")
    except Exception as e:
        print(f"\n❌ Experiment 1 failed: {e}")
        results['experiment1'] = {'error': str(e)}

    # Run Experiment 2
    print("\n" + "=" * 70)
    print("STARTING EXPERIMENT 2: ADDING NOISE")
    print("=" * 70)
    try:
        exp2 = Experiment2Noise()
        summary2 = exp2.run_full_experiment()
        results['experiment2'] = summary2
        print("\n✅ Experiment 2 completed successfully!")
    except Exception as e:
        print(f"\n❌ Experiment 2 failed: {e}")
        results['experiment2'] = {'error': str(e)}

    # Run Experiment 3
    print("\n" + "=" * 70)
    print("STARTING EXPERIMENT 3: RAG IMPLEMENTATION")
    print("=" * 70)
    try:
        exp3 = Experiment3RAG()
        summary3 = exp3.run_full_experiment()
        results['experiment3'] = summary3
        print("\n✅ Experiment 3 completed successfully!")
    except Exception as e:
        print(f"\n❌ Experiment 3 failed: {e}")
        results['experiment3'] = {'error': str(e)}

    # Generate final comparison
    print("\n" + "=" * 70)
    print("FINAL COMPARISON")
    print("=" * 70)

    if all('error' not in r for r in results.values()):
        print("\n📊 Accuracy Comparison:")
        print(f"  Experiment 1 (Baseline):      {results['experiment1'].get('overall_accuracy', 0):.2%}")
        print(f"  Experiment 2 (With Noise):    {results['experiment2'].get('accuracy_with_noise', 0):.2%}")
        print(f"  Experiment 3 (RAG Solution):  {results['experiment3'].get('accuracy_with_rag', 0):.2%}")

        # Save combined results
        results_dir = Path('results')
        final_file = results_dir / 'all_experiments_summary.json'
        with open(final_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Complete results saved to {final_file}")

        print("\n" + "=" * 70)
        print("✅ ALL EXPERIMENTS COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print("\n📌 Next Steps:")
        print("  1. Review results in results/ directory")
        print("  2. Open Jupyter notebook: jupyter notebook notebooks/results_analysis.ipynb")
        print("  3. View visualizations in results/experiment*/")
        print("\n")
    else:
        print("\n⚠️  Some experiments failed. Check errors above.")


if __name__ == '__main__':
    main()
