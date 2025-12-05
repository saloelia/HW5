"""
Experiment 3: RAG Implementation

Implements Retrieval-Augmented Generation using embeddings and vector database
to solve the "lost in the middle" problem by retrieving only relevant facts.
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
import chromadb
from chromadb.config import Settings


class Experiment3RAG:
    """
    Experiment 3: RAG solution with embeddings and vector retrieval.

    This experiment demonstrates how RAG solves context window problems
    by retrieving only relevant documents using semantic similarity.
    """

    def __init__(self, config_path: str = None):
        """
        Initialize experiment.

        Args:
            config_path: Path to configuration file
        """
        self.config = load_config(config_path)
        self.exp_config = self.config.get_experiment_config(3)

        # Initialize components
        self.data_generator = DataGenerator(seed=self.config.random_seed)
        self.llm_client = OllamaClient(
            model=self.config.ollama_model,
            temperature=self.config.get('llm.temperature', 0.1),
            max_tokens=self.config.get('llm.max_tokens', 100)
        )
        self.evaluator = Evaluator(case_sensitive=False)
        self.visualizer = Visualizer()

        # Vector database
        self.collection = None
        self.chroma_client = None

        # Results storage
        self.results = []
        self.facts = []
        self.noise_docs = []

    def setup(self):
        """Set up experiment data and environment."""
        print("=" * 60)
        print("Experiment 3: RAG Implementation")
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
        noise_length = 100
        print(f"🔊 Generating {num_noise} noise documents...")
        self.noise_docs = self.data_generator.generate_noise(num_noise, noise_length)

        # Set up vector database
        print(f"\n💾 Setting up Chroma vector database...")
        output_dir = Path(self.exp_config.get('output_dir', './results/experiment3'))
        output_dir.mkdir(parents=True, exist_ok=True)

        chroma_dir = output_dir / 'chroma_db'
        self.chroma_client = chromadb.PersistentClient(path=str(chroma_dir))

        # Create or get collection
        embedding_model = self.exp_config.get('embedding_model', 'nomic-embed-text')
        try:
            self.collection = self.chroma_client.get_or_create_collection(
                name="facts_collection",
                metadata={"hnsw:space": "cosine"}
            )
        except Exception as e:
            print(f"Warning: {e}")
            self.collection = self.chroma_client.create_collection(
                name="facts_collection",
                metadata={"hnsw:space": "cosine"}
            )

        # Index all documents (facts + noise)
        print(f"🔍 Indexing {len(self.facts) + len(self.noise_docs)} documents...")

        documents = []
        metadatas = []
        ids = []

        # Add facts
        for fact in self.facts:
            documents.append(fact['text'])
            metadatas.append({
                'type': 'fact',
                'fact_id': fact['id'],
                'answer': fact['answer']
            })
            ids.append(f"fact_{fact['id']}")

        # Add noise
        for i, noise in enumerate(self.noise_docs):
            documents.append(noise)
            metadatas.append({'type': 'noise'})
            ids.append(f"noise_{i}")

        # Use Ollama embeddings
        print(f"   Generating embeddings with {embedding_model}...")
        embeddings = []
        for doc in tqdm(documents, desc="Embedding documents"):
            try:
                # Generate embedding using Ollama
                response = self.llm_client.client.embeddings(
                    model=embedding_model,
                    prompt=doc
                )
                embeddings.append(response['embedding'])
            except Exception as e:
                print(f"Error generating embedding: {e}")
                # Use zero vector as fallback
                embeddings.append([0.0] * 768)

        # Add to collection
        self.collection.add(
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

        print(f"✓ Indexed {len(documents)} documents in vector database")

        # Save facts to file
        facts_file = output_dir / 'facts.json'
        self.data_generator.save_to_file(self.facts, str(facts_file))
        print(f"✓ Facts saved to {facts_file}")

        return True

    def run(self):
        """Execute the experiment."""
        num_runs = self.exp_config.get('num_runs', 5)
        top_k = self.exp_config.get('top_k', 3)

        print(f"\n🧪 Running RAG experiment with {num_runs} runs...")
        print(f"Retrieving top-{top_k} most relevant documents per query")

        # Test each fact with RAG retrieval
        for fact in tqdm(self.facts, desc="Testing facts with RAG"):
            for run in range(num_runs):
                result = self._test_fact_with_rag(fact, run, top_k)
                self.results.append(result)

        print(f"\n✓ Completed {len(self.results)} tests")

    def _test_fact_with_rag(self,
                           target_fact: Dict[str, str],
                           run_num: int,
                           top_k: int = 3) -> Dict[str, Any]:
        """
        Test retrieving a fact using RAG.

        Args:
            target_fact: The fact to retrieve
            run_num: Run number for this test
            top_k: Number of documents to retrieve

        Returns:
            Dictionary with test results
        """
        question = target_fact['question']

        # Generate query embedding
        embedding_model = self.exp_config.get('embedding_model', 'nomic-embed-text')
        try:
            response = self.llm_client.client.embeddings(
                model=embedding_model,
                prompt=question
            )
            query_embedding = response['embedding']
        except Exception as e:
            print(f"Error generating query embedding: {e}")
            query_embedding = [0.0] * 768

        # Retrieve relevant documents
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        # Build context from retrieved documents
        retrieved_docs = results['documents'][0] if results['documents'] else []
        retrieved_metadata = results['metadatas'][0] if results['metadatas'] else []

        context = "\n".join(retrieved_docs)

        # Check if target fact was retrieved
        target_retrieved = any(
            meta.get('fact_id') == target_fact['id']
            for meta in retrieved_metadata
        )

        # Generate answer
        llm_response = self.llm_client.generate(question, context)

        # Check if answer is correct
        prediction = llm_response['response']
        answer = target_fact['answer']

        is_correct = answer.lower() in prediction.lower()

        return {
            'fact_id': target_fact['id'],
            'question': question,
            'answer': answer,
            'prediction': prediction,
            'run': run_num,
            'correct': is_correct,
            'target_retrieved': target_retrieved,
            'num_retrieved': len(retrieved_docs),
            'context_length': len(context.split()),
            'response_tokens': llm_response['total_tokens'],
            'duration': llm_response['duration'],
        }

    def analyze(self):
        """Analyze experiment results."""
        print("\n" + "=" * 60)
        print("ANALYSIS")
        print("=" * 60)

        # Overall accuracy with RAG
        correct_count = sum(1 for r in self.results if r['correct'])
        total_count = len(self.results)
        accuracy_with_rag = correct_count / total_count if total_count > 0 else 0

        # Retrieval accuracy
        retrieved_count = sum(1 for r in self.results if r['target_retrieved'])
        retrieval_accuracy = retrieved_count / total_count if total_count > 0 else 0

        print(f"\n📊 RAG Performance:")
        print(f"   Answer Accuracy: {accuracy_with_rag:.2%}")
        print(f"   Retrieval Accuracy: {retrieval_accuracy:.2%}")
        print(f"   Correct: {correct_count}/{total_count}")
        print(f"   Target Retrieved: {retrieved_count}/{total_count}")
        print(f"   Average context length: {sum(r['context_length'] for r in self.results) / len(self.results):.0f} words")

        # Save numerical results
        output_dir = Path(self.exp_config.get('output_dir', './results/experiment3'))
        results_file = output_dir / 'results.json'
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"\n💾 Results saved to {results_file}")

        # Summary
        summary = {
            'experiment': 'Experiment 3: RAG Implementation',
            'accuracy_with_rag': accuracy_with_rag,
            'retrieval_accuracy': retrieval_accuracy,
            'total_tests': total_count,
            'num_facts': len(self.facts),
            'num_noise_docs': len(self.noise_docs),
            'num_runs': self.exp_config.get('num_runs', 5),
            'top_k': self.exp_config.get('top_k', 3),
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
        print("✅ Experiment 3 Complete!")
        print("=" * 60)

        return summary


def main():
    """Main entry point."""
    experiment = Experiment3RAG()
    experiment.run_full_experiment()


if __name__ == '__main__':
    main()
