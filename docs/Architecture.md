# System Architecture Documentation

**Project**: RAG Research - Lost in the Middle Investigation
**Version**: 1.0
**Date**: December 2025
**Author**: M.Sc. Computer Science Student

---

## Table of Contents

1. [Overview](#overview)
2. [C4 Model Architecture](#c4-model-architecture)
3. [Component Architecture](#component-architecture)
4. [Data Flow](#data-flow)
5. [Deployment Architecture](#deployment-architecture)
6. [Technology Stack](#technology-stack)
7. [API Contracts](#api-contracts)

---

## 1. Overview

This document describes the software architecture for the RAG research project investigating the "lost in the middle" phenomenon in Large Language Models (LLMs).

### 1.1 System Purpose

The system implements three experimental workflows to:
- Demonstrate context window limitations in LLMs
- Measure performance degradation with noise
- Validate RAG as a solution

### 1.2 Key Architectural Principles

- **Modularity**: Clear separation of concerns (data, experiments, utils)
- **Reusability**: Building blocks pattern for components
- **Testability**: Each component independently testable
- **Configurability**: External configuration via YAML and .env files
- **Reproducibility**: Fixed random seeds, versioned dependencies

---

## 2. C4 Model Architecture

### Level 1: System Context Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                         User (Researcher)                       │
│                 Runs experiments, analyzes results              │
│                                                                 │
└──────────────────────────────┬──────────────────────────────────┘
                               │
                               │ Executes experiments
                               │ Views results
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│                   RAG Research System                           │
│                                                                 │
│  • Generates synthetic data                                     │
│  • Runs three experiments (Baseline, Noise, RAG)               │
│  • Evaluates accuracy metrics                                   │
│  • Produces visualizations and analysis                         │
│                                                                 │
└───────┬─────────────────────────────────────┬───────────────────┘
        │                                     │
        │ Uses                                │ Uses
        ▼                                     ▼
┌───────────────────┐              ┌──────────────────────┐
│   Ollama Service  │              │   Chroma Vector DB   │
│                   │              │                      │
│  • tinyllama LLM  │              │  • Stores embeddings │
│  • nomic-embed    │              │  • Similarity search │
└───────────────────┘              └──────────────────────┘
```

### Level 2: Container Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                      RAG Research System                            │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │             Experiment Layer (Python)                        │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐            │  │
│  │  │   Exp 1    │  │   Exp 2    │  │   Exp 3    │            │  │
│  │  │  Baseline  │  │   Noise    │  │    RAG     │            │  │
│  │  └────────────┘  └────────────┘  └────────────┘            │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                           │                                         │
│                           ▼                                         │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │           Utilities Layer (Python Modules)                   │  │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │  │
│  │  │   Data   │  │   LLM    │  │   Eval   │  │  Visual  │   │  │
│  │  │Generator │  │  Client  │  │ Metrics  │  │  Charts  │   │  │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                           │                                         │
│                           ▼                                         │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │         Configuration Layer (YAML, .env)                     │  │
│  │  • Experiment parameters  • API endpoints  • Random seeds    │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │         Analysis Layer (Jupyter Notebook)                    │  │
│  │  • Statistical analysis  • Visualizations  • Reporting       │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Level 3: Component Diagram

See [Section 3: Component Architecture](#3-component-architecture) below.

---

## 3. Component Architecture

### 3.1 Experiment Components

#### Experiment 1: Baseline
```
┌────────────────────────────────────────┐
│     Experiment1Baseline                │
├────────────────────────────────────────┤
│ Responsibilities:                      │
│ • Generate 20 facts                    │
│ • Test at 3 positions (begin/mid/end) │
│ • Run 5 trials per position           │
│ • Calculate position accuracies        │
├────────────────────────────────────────┤
│ Dependencies:                          │
│ • DataGenerator                        │
│ • OllamaClient                         │
│ • Evaluator                            │
│ • Visualizer                           │
└────────────────────────────────────────┘
```

#### Experiment 2: Noise
```
┌────────────────────────────────────────┐
│     Experiment2Noise                   │
├────────────────────────────────────────┤
│ Responsibilities:                      │
│ • Reuse facts from Exp 1              │
│ • Generate 50 noise documents         │
│ • Test with middle position           │
│ • Measure accuracy degradation        │
├────────────────────────────────────────┤
│ Dependencies:                          │
│ • DataGenerator                        │
│ • OllamaClient                         │
│ • Evaluator                            │
└────────────────────────────────────────┘
```

#### Experiment 3: RAG
```
┌────────────────────────────────────────┐
│     Experiment3RAG                     │
├────────────────────────────────────────┤
│ Responsibilities:                      │
│ • Generate embeddings (nomic-embed)   │
│ • Build Chroma vector database        │
│ • Retrieve top-K similar documents    │
│ • Measure retrieval + answer accuracy │
├────────────────────────────────────────┤
│ Dependencies:                          │
│ • DataGenerator                        │
│ • OllamaClient (LLM + embeddings)     │
│ • Chroma (vector DB)                   │
│ • Evaluator                            │
│ • LangChain (RAG pipeline)            │
└────────────────────────────────────────┘
```

### 3.2 Utility Components

#### DataGenerator
```python
class DataGenerator:
    """
    Generates synthetic facts and noise documents.

    Input Data:
    - num_facts: int (1-100)
    - num_noise: int (0-200)
    - seed: int (for reproducibility)

    Output Data:
    - List[Dict]: Facts with id, text, question, answer
    - List[str]: Noise documents

    Setup Data:
    - Fact templates (capitals, populations, dates)
    - Noise templates (filler text)
    - Random seed (default: 42)
    """

    Methods:
    - generate_facts(n) -> List[Dict]
    - generate_noise(n, length) -> List[str]
    - create_context(facts, position, target_id) -> str
```

#### OllamaClient
```python
class OllamaClient:
    """
    Interface to Ollama LLM service.

    Input Data:
    - prompt: str
    - context: str (optional)
    - model: str (default: "tinyllama")

    Output Data:
    - Dict with prediction, tokens, duration

    Setup Data:
    - base_url: str (default: http://localhost:11434)
    - temperature: float (default: 0.1)
    - max_tokens: int (default: 100)
    """

    Methods:
    - generate(prompt, context, system_prompt) -> Dict
    - embed(text, model) -> List[float]
    - health_check() -> bool
```

#### Evaluator
```python
class Evaluator:
    """
    Calculates accuracy metrics.

    Input Data:
    - predictions: List[str]
    - ground_truth: List[str]
    - case_sensitive: bool (default: False)

    Output Data:
    - accuracy: float (0.0 to 1.0)
    - Dict[position, accuracy] for position analysis

    Setup Data:
    - Matching strategy (exact, contains, fuzzy)
    """

    Methods:
    - exact_match_accuracy(preds, truth) -> float
    - contains_match_accuracy(preds, truth) -> float
    - position_accuracy(results, positions) -> Dict
```

#### Visualizer
```python
class Visualizer:
    """
    Generates plots and charts.

    Input Data:
    - data: pd.DataFrame or Dict
    - chart_type: str (bar, line, heatmap, box)

    Output Data:
    - PNG files saved to results directory

    Setup Data:
    - Style: seaborn-v0_8
    - DPI: 300 (publication quality)
    - Color palette: husl
    """

    Methods:
    - plot_position_accuracy(data, output_path)
    - plot_comparison(data, output_path)
    - plot_heatmap(data, output_path)
```

---

## 4. Data Flow

### 4.1 Experiment 1 Data Flow

```
User -> run_experiment1.py
  │
  ├─> ConfigLoader.load("config.yaml")
  │     └─> experiment1: {num_facts: 20, positions: [...], num_runs: 5}
  │
  ├─> DataGenerator.generate_facts(20)
  │     └─> [{id: 0, text: "...", question: "...", answer: "..."}, ...]
  │
  ├─> For each fact, each position, each run:
  │   ├─> DataGenerator.create_context(facts, position, target_id)
  │   │     └─> "Fact1. Fact2. ... Target Fact ... FactN."
  │   │
  │   ├─> OllamaClient.generate(question, context)
  │   │     └─> {prediction: "...", tokens: 25, duration: 1.2}
  │   │
  │   └─> Evaluator.check_answer(prediction, ground_truth)
  │         └─> correct: True/False
  │
  ├─> Calculate position accuracies
  │     └─> {beginning: 1.0, middle: 0.96, end: 0.94}
  │
  ├─> Visualizer.plot_position_accuracy(results)
  │     └─> results/experiment1/position_accuracy.png
  │
  └─> Save results
        ├─> results/experiment1/facts.json
        ├─> results/experiment1/results.json
        └─> results/experiment1/summary.json
```

### 4.2 Experiment 3 (RAG) Data Flow

```
User -> run_experiment3.py
  │
  ├─> Load facts and noise from Experiment 2
  │
  ├─> For each document:
  │   ├─> OllamaClient.embed(document.text, "nomic-embed-text")
  │   │     └─> [0.12, -0.34, 0.56, ...] (768-dim vector)
  │   │
  │   └─> Chroma.add(embedding, metadata={id, text})
  │
  ├─> For each query:
  │   ├─> OllamaClient.embed(query, "nomic-embed-text")
  │   │     └─> query_vector [768-dim]
  │   │
  │   ├─> Chroma.similarity_search(query_vector, top_k=3)
  │   │     └─> [doc1, doc2, doc3] (most similar documents)
  │   │
  │   ├─> Check if target fact was retrieved
  │   │     └─> target_retrieved: True/False
  │   │
  │   ├─> Create context from retrieved docs only
  │   │     └─> "doc1. doc2. doc3." (much smaller than full corpus)
  │   │
  │   ├─> OllamaClient.generate(query, small_context)
  │   │     └─> {prediction: "...", tokens: 20, duration: 0.8}
  │   │
  │   └─> Evaluator.check_answer(prediction, ground_truth)
  │         └─> correct: True/False
  │
  └─> Calculate metrics
        ├─> retrieval_accuracy: 0.80 (found target in top-3)
        ├─> answer_accuracy: 0.82 (correct answer given context)
        └─> avg_context_length: 18.85 words (vs 3325 in Exp 2)
```

---

## 5. Deployment Architecture

### 5.1 Local Development Setup

```
┌──────────────────────────────────────────────┐
│         Developer Machine (Linux/WSL)        │
├──────────────────────────────────────────────┤
│                                              │
│  ┌────────────────────────────────────────┐ │
│  │  Python 3.9+ Virtual Environment       │ │
│  │  (venv/)                                │ │
│  │  • Source code (src/)                  │ │
│  │  • Dependencies (requirements.txt)     │ │
│  │  • Tests (tests/)                      │ │
│  └────────────────────────────────────────┘ │
│                   │                          │
│                   │ HTTP API calls           │
│                   ▼                          │
│  ┌────────────────────────────────────────┐ │
│  │  Ollama Service (localhost:11434)      │ │
│  │  • tinyllama model (1.1B params)       │ │
│  │  • nomic-embed-text (embeddings)       │ │
│  └────────────────────────────────────────┘ │
│                   │                          │
│                   │ Reads/Writes             │
│                   ▼                          │
│  ┌────────────────────────────────────────┐ │
│  │  File System                            │ │
│  │  • Config: config.yaml, .env           │ │
│  │  • Results: results/experiment*/       │ │
│  │  • Vector DB: chroma_db/               │ │
│  └────────────────────────────────────────┘ │
│                                              │
└──────────────────────────────────────────────┘
```

### 5.2 Runtime Environment

| Component | Technology | Port/Location |
|-----------|-----------|---------------|
| Python Runtime | Python 3.12.3 | - |
| Virtual Env | venv | ./venv/ |
| Ollama LLM | Ollama Service | localhost:11434 |
| Vector DB | Chroma | ./results/experiment3/chroma_db/ |
| Configuration | YAML + .env | ./config/, ./.env |
| Results Storage | JSON + PNG | ./results/ |
| Analysis | Jupyter | localhost:8888 |

---

## 6. Technology Stack

### 6.1 Core Technologies

```
┌─────────────────────────────────────────────────────┐
│              Application Layer                      │
│  • Python 3.9+ (implementation language)           │
│  • pytest (testing framework)                      │
│  • Jupyter (interactive analysis)                  │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│              Framework Layer                        │
│  • LangChain (RAG orchestration)                   │
│  • Pandas (data manipulation)                      │
│  • NumPy (numerical operations)                    │
│  • Matplotlib/Seaborn (visualization)              │
└─────────────────────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────┐
│            Infrastructure Layer                     │
│  • Ollama (LLM inference)                          │
│  • Chroma (vector database)                        │
│  • SentenceTransformers (embeddings)               │
└─────────────────────────────────────────────────────┘
```

### 6.2 Dependency Versions

```yaml
Core Dependencies:
  - ollama>=0.1.0
  - langchain>=0.1.0
  - chromadb>=0.4.22
  - sentence-transformers>=2.3.1

Analysis:
  - numpy>=1.24.0
  - pandas>=2.0.0
  - matplotlib>=3.7.0
  - seaborn>=0.12.0
  - scipy>=1.11.0

Development:
  - pytest>=7.4.0
  - pytest-cov>=4.1.0
  - jupyter>=1.0.0

Configuration:
  - pyyaml>=6.0
  - python-dotenv>=1.0.0
```

---

## 7. API Contracts

### 7.1 DataGenerator API

```python
# Contract for fact generation
generate_facts(num_facts: int, seed: int = 42) -> List[Dict[str, Any]]

Input:
  - num_facts: 1 <= n <= 100 (validated)
  - seed: Any integer for reproducibility

Output: List of dictionaries with schema:
  {
    "id": int,
    "text": str,  # e.g., "Paris is the capital of France."
    "type": str,  # e.g., "capital", "population", "date"
    "question": str,  # e.g., "What is the capital of France?"
    "answer": str  # e.g., "Paris"
  }

Errors:
  - ValueError: if num_facts < 1 or > 100
  - TypeError: if seed is not an integer
```

### 7.2 OllamaClient API

```python
# Contract for LLM generation
generate(
    prompt: str,
    context: str = "",
    system_prompt: str = "",
    model: str = "tinyllama"
) -> Dict[str, Any]

Input:
  - prompt: Non-empty string (required)
  - context: Optional context string
  - system_prompt: Optional system instruction
  - model: Model name (default: "tinyllama")

Output:
  {
    "prediction": str,  # Model's answer
    "tokens": int,  # Number of tokens generated
    "duration": float  # Time in seconds
  }

Errors:
  - ConnectionError: if Ollama service unreachable
  - TimeoutError: if request exceeds 30s timeout
  - ValueError: if model not available
```

### 7.3 Evaluator API

```python
# Contract for accuracy evaluation
exact_match_accuracy(
    predictions: List[str],
    ground_truth: List[str],
    case_sensitive: bool = False
) -> float

Input:
  - predictions: List of predicted answers
  - ground_truth: List of correct answers
  - case_sensitive: Whether to match case (default: False)

Output:
  - float: Accuracy between 0.0 and 1.0

Validation:
  - len(predictions) == len(ground_truth)
  - All elements are strings

Errors:
  - ValueError: if input lists have different lengths
  - TypeError: if inputs contain non-strings
```

---

## 8. Security Considerations

### 8.1 API Key Management

- All sensitive credentials stored in `.env` file (not committed)
- `.env.example` provided as template
- Environment variables accessed via `os.environ.get()`
- `.gitignore` prevents accidental commits

### 8.2 Input Validation

- All user inputs validated before processing
- Type checking enforced (Python type hints)
- Range validation for numeric parameters
- Path traversal prevention for file operations

### 8.3 Error Handling

- Graceful degradation on service failures
- Clear error messages without exposing internals
- Logging for debugging (not sensitive data)
- Timeout protection for long-running operations

---

## 9. Performance Considerations

### 9.1 Optimization Strategies

1. **Batch Processing**: Group similar operations (embeddings, LLM calls)
2. **Caching**: Reuse facts across experiments
3. **Vector Index**: Chroma uses HNSW for fast similarity search
4. **Model Selection**: tinyllama chosen for speed vs accuracy tradeoff

### 9.2 Resource Requirements

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| RAM | 8 GB | 16 GB |
| CPU | 4 cores | 8 cores |
| Disk | 5 GB | 10 GB |
| GPU | None | Optional (speeds up inference) |

---

## 10. Monitoring and Observability

### 10.1 Metrics Collected

- Experiment duration (per run, total)
- LLM response time (per query)
- Token counts (input, output)
- Accuracy metrics (position, overall, retrieval)
- Context length statistics

### 10.2 Logging

```python
# Logging levels used:
INFO: Normal operation progress
WARNING: Degraded performance or retries
ERROR: Operation failures
DEBUG: Detailed diagnostic information
```

---

## Appendix: UML Class Diagram

```
┌─────────────────────────────┐
│      DataGenerator          │
├─────────────────────────────┤
│ - seed: int                 │
│ - templates: Dict           │
├─────────────────────────────┤
│ + generate_facts(n): List   │
│ + generate_noise(n): List   │
│ + create_context(...): str  │
└─────────────────────────────┘
             △
             │ uses
             │
┌─────────────────────────────┐
│      OllamaClient           │
├─────────────────────────────┤
│ - base_url: str             │
│ - model: str                │
│ - temperature: float        │
├─────────────────────────────┤
│ + generate(...): Dict       │
│ + embed(text): List[float]  │
│ + health_check(): bool      │
└─────────────────────────────┘
             △
             │ uses
             │
┌─────────────────────────────┐      ┌─────────────────────────────┐
│      Experiment1            │      │      Evaluator              │
├─────────────────────────────┤      ├─────────────────────────────┤
│ - config: Dict              │      │ - case_sensitive: bool      │
│ - results: List             │◄─────┤                             │
├─────────────────────────────┤ uses ├─────────────────────────────┤
│ + run(): None               │      │ + exact_match(...): float   │
│ + save_results(): None      │      │ + contains_match(...): float│
└─────────────────────────────┘      │ + position_accuracy(...): D│
                                     └─────────────────────────────┘
```

---

**Document Version**: 1.0
**Last Updated**: December 2025
**Status**: Complete
