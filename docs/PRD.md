# Product Requirements Document (PRD)
## RAG Research Project: Lost in the Middle Investigation

**Version**: 1.0
**Date**: December 5, 2025
**Author**: Student, M.Sc. Computer Science
**Instructor**: Dr. Yoram Segal

---

## 1. Executive Summary

### 1.1 Overview

This document defines the requirements for a research software project investigating the "lost in the middle" phenomenon in Large Language Models (LLMs) and demonstrating how Retrieval-Augmented Generation (RAG) solves this problem.

The project consists of three systematic experiments that explore context window limitations, noise effects, and RAG solutions using Ollama, LangChain, and vector databases.

### 1.2 Project Goals

- **Research Goal**: Demonstrate empirically how RAG solves context window problems in LLMs
- **Educational Goal**: Apply academic rigor to software development for M.Sc. research
- **Technical Goal**: Build a reproducible, well-tested experimental framework

### 1.3 Success Criteria

| Criterion | Target | Measurement |
|-----------|--------|-------------|
| Code Coverage | ≥70% | pytest-cov |
| Experiment Runs | 5+ per config | Statistical significance |
| Documentation | Comprehensive | README, docstrings, PRD, architecture |
| Reproducibility | 100% | Fixed random seeds, versioned dependencies |
| Academic Standards | High | Following submission guidelines v2.0 |

## 2. Problem Statement

### 2.1 User Problem

Researchers and developers face fundamental limitations when using LLMs:

1. **Context Window Constraints**: LLMs struggle to retrieve information from the middle of long contexts
2. **Noise Sensitivity**: Performance degrades significantly with irrelevant information
3. **Lack of Empirical Evidence**: Need systematic experiments to quantify these effects

### 2.2 Target Users

- **Primary**: M.Sc. Computer Science students and researchers
- **Secondary**: RAG developers, LLM practitioners
- **Tertiary**: Academic reviewers, future students

### 2.3 Use Cases

| ID | Use Case | Actor | Goal |
|----|----------|-------|------|
| UC1 | Run baseline experiment | Researcher | Measure position effects on retrieval |
| UC2 | Test with noise | Researcher | Quantify noise impact |
| UC3 | Implement RAG | Researcher | Demonstrate solution effectiveness |
| UC4 | Analyze results | Researcher | Generate insights and visualizations |
| UC5 | Reproduce experiments | Future researcher | Validate findings |

## 3. Functional Requirements

### 3.1 Experiment 1: Baseline

**FR1.1**: System shall generate N synthetic fact documents (configurable, default 20)

**FR1.2**: System shall test each fact at three positions: beginning, middle, end

**FR1.3**: System shall measure retrieval accuracy by position

**FR1.4**: System shall run multiple trials (configurable, default 5) for statistical validity

**FR1.5**: System shall output results in JSON format with metadata

**FR1.6**: System shall generate position accuracy visualization

### 3.2 Experiment 2: Noise Testing

**FR2.1**: System shall reuse facts from Experiment 1

**FR2.2**: System shall generate M noise documents (configurable, default 50)

**FR2.3**: System shall place target fact in middle position (hardest)

**FR2.4**: System shall measure accuracy degradation compared to baseline

**FR2.5**: System shall output noise documents and results separately

### 3.3 Experiment 3: RAG Implementation

**FR3.1**: System shall generate embeddings using nomic-embed-text model

**FR3.2**: System shall store embeddings in Chroma vector database

**FR3.3**: System shall implement semantic retrieval with configurable top-K (default 3)

**FR3.4**: System shall measure both retrieval accuracy and answer accuracy

**FR3.5**: System shall persist vector database for reproducibility

**FR3.6**: System shall demonstrate improved accuracy vs. Experiment 2

### 3.4 Analysis and Reporting

**FR4.1**: System shall provide Jupyter notebook for interactive analysis

**FR4.2**: System shall generate comparison visualizations across all experiments

**FR4.3**: System shall calculate statistical measures (mean, std, min, max, median)

**FR4.4**: System shall export final summary with all metrics

## 4. Non-Functional Requirements

### 4.1 Performance

**NFR1.1**: Single experiment shall complete within 30 minutes on standard hardware

**NFR1.2**: System shall support batch processing for efficiency

**NFR1.3**: Memory usage shall not exceed 8GB RAM

**NFR1.4**: Vector database operations shall use optimized indexing (HNSW)

### 4.2 Reliability

**NFR2.1**: Experiments shall be reproducible with fixed random seeds

**NFR2.2**: System shall gracefully handle Ollama connection errors

**NFR2.3**: System shall validate all inputs before processing

**NFR2.4**: System shall provide clear error messages for common failures

### 4.3 Usability

**NFR3.1**: Installation shall require ≤5 commands (virtualenv, pip, ollama pull)

**NFR3.2**: Each experiment shall be runnable with single Python command

**NFR3.3**: README shall provide complete setup and usage instructions

**NFR3.4**: Error messages shall include troubleshooting hints

### 4.4 Maintainability

**NFR4.1**: Code shall follow modular "building blocks" design

**NFR4.2**: Each module shall have single responsibility

**NFR4.3**: All functions shall include comprehensive docstrings

**NFR4.4**: Test coverage shall be ≥70%

**NFR4.5**: Configuration shall be externalized (YAML, .env)

### 4.5 Portability

**NFR5.1**: System shall run on Linux, macOS, and Windows WSL2

**NFR5.2**: Dependencies shall be pinned with version constraints

**NFR5.3**: Package shall follow Python packaging standards (pyproject.toml)

**NFR5.4**: System shall work with Python 3.9+

### 4.6 Scalability

**NFR6.1**: System shall support parameter exploration (varying top-K, context sizes)

**NFR6.2**: Data generator shall support 1-100 facts

**NFR6.3**: Vector database shall efficiently handle 100+ documents

## 5. System Architecture

### 5.1 High-Level Architecture

```
┌─────────────────────────────────────────────────┐
│           Experiment Layer                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │  Exp 1   │  │  Exp 2   │  │  Exp 3   │      │
│  │ Baseline │  │  Noise   │  │   RAG    │      │
│  └──────────┘  └──────────┘  └──────────┘      │
└─────────────────────────────────────────────────┘
                     ▼
┌─────────────────────────────────────────────────┐
│              Utilities Layer                     │
│  ┌────────────┐  ┌──────────┐  ┌──────────┐    │
│  │    Data    │  │   LLM    │  │  Eval    │    │
│  │ Generator  │  │  Client  │  │ Metrics  │    │
│  └────────────┘  └──────────┘  └──────────┘    │
└─────────────────────────────────────────────────┘
                     ▼
┌─────────────────────────────────────────────────┐
│          Infrastructure Layer                    │
│  ┌─────────┐  ┌──────────┐  ┌──────────┐       │
│  │ Ollama  │  │  Chroma  │  │  Config  │       │
│  │  LLM    │  │ Vector DB│  │  YAML    │       │
│  └─────────┘  └──────────┘  └──────────┘       │
└─────────────────────────────────────────────────┘
```

### 5.2 Component Responsibilities

| Component | Responsibility | Dependencies |
|-----------|---------------|--------------|
| DataGenerator | Create synthetic facts and noise | random, json |
| OllamaClient | Interface to Ollama LLM | ollama |
| Evaluator | Calculate accuracy metrics | numpy |
| Visualizer | Generate plots and charts | matplotlib, seaborn |
| Config | Load and validate configuration | yaml, dotenv |
| Experiment1 | Run baseline position tests | All utilities |
| Experiment2 | Run noise degradation tests | All utilities |
| Experiment3 | Run RAG solution tests | All utilities + chromadb |

### 5.3 Data Flow

1. **Input**: Configuration (YAML, .env)
2. **Generation**: Synthetic facts and noise
3. **Processing**: LLM inference or RAG retrieval
4. **Evaluation**: Accuracy calculation
5. **Output**: Results (JSON), visualizations (PNG), analysis (Jupyter)

## 6. Technical Specifications

### 6.1 Technology Stack

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| LLM | Ollama | Latest | Local inference |
| Model | tinyllama | Latest | Text generation |
| Embeddings | nomic-embed-text | Latest | Semantic vectors |
| Vector DB | Chroma | ≥0.4.22 | Similarity search |
| Framework | LangChain | ≥0.1.0 | RAG orchestration |
| Language | Python | ≥3.9 | Implementation |
| Testing | pytest | ≥7.4.0 | Unit tests |
| Analysis | Jupyter | ≥1.0.0 | Interactive analysis |

### 6.2 API Specifications

#### DataGenerator API

```python
class DataGenerator:
    def __init__(self, seed: int = 42)
    def generate_facts(self, num_facts: int) -> List[Dict[str, str]]
    def generate_noise(self, num_noise: int, length: int) -> List[str]
    def create_context(self, facts, position, target_id, noise_docs) -> str
```

#### OllamaClient API

```python
class OllamaClient:
    def __init__(self, model, temperature, max_tokens, base_url)
    def generate(self, prompt, context, system_prompt) -> Dict[str, Any]
    def embed(self, text) -> List[float]
```

#### Evaluator API

```python
class Evaluator:
    def __init__(self, case_sensitive: bool = False)
    def exact_match_accuracy(self, predictions, ground_truth) -> float
    def contains_match_accuracy(self, predictions, ground_truth) -> float
    def position_accuracy(self, results, positions) -> Dict[str, float]
```

### 6.3 Data Schemas

#### Fact Document
```json
{
  "id": 0,
  "text": "Paris is the capital of France.",
  "type": "capital",
  "question": "What is the capital of France?",
  "answer": "Paris"
}
```

#### Result Entry
```json
{
  "fact_id": 0,
  "question": "What is the capital of France?",
  "answer": "Paris",
  "prediction": "Paris",
  "position": "beginning",
  "run": 0,
  "correct": true,
  "context_length": 450,
  "response_tokens": 25,
  "duration": 1.23
}
```

## 7. Dependencies and Constraints

### 7.1 External Dependencies

- **Ollama**: Must be installed and running locally
- **Models**: tinyllama and nomic-embed-text must be pulled
- **Network**: Internet required for initial setup only

### 7.2 Constraints

- **Hardware**: Minimum 8GB RAM, 5GB disk space
- **Time**: Each experiment ~10-30 minutes
- **Platform**: Linux/macOS/WSL2 (not native Windows)

### 7.3 Assumptions

- User has basic Python knowledge
- User can run command-line tools
- Ollama service is accessible at localhost:11434
- Results directory has write permissions

## 8. Timeline and Milestones

| Milestone | Deliverables | Status |
|-----------|-------------|--------|
| M1: Setup | Project structure, configs | ✅ Complete |
| M2: Core Utils | DataGenerator, LLM client, evaluator | ✅ Complete |
| M3: Experiment 1 | Baseline implementation | ✅ Complete |
| M4: Experiment 2 | Noise testing | ✅ Complete |
| M5: Experiment 3 | RAG implementation | ✅ Complete |
| M6: Testing | Unit tests ≥70% coverage | ✅ Complete |
| M7: Analysis | Jupyter notebook, visualizations | ✅ Complete |
| M8: Documentation | README, PRD, CLAUDE.md | ✅ Complete |

## 9. Quality Metrics

### 9.1 Code Quality (ISO 25010)

| Quality Attribute | Metric | Target |
|------------------|--------|--------|
| Functional Suitability | Feature completeness | 100% |
| Performance Efficiency | Experiment runtime | <30 min |
| Compatibility | Python versions | 3.9-3.11 |
| Usability | Setup steps | ≤5 commands |
| Reliability | Test pass rate | 100% |
| Security | No hardcoded secrets | 100% |
| Maintainability | Code coverage | ≥70% |
| Portability | Platform support | 3 platforms |

### 9.2 Academic Quality

| Criterion | Target | Verification |
|-----------|--------|--------------|
| Reproducibility | 100% | Fixed seeds, versioned deps |
| Statistical Rigor | 5+ runs | Multiple trials, std dev |
| Documentation | Comprehensive | README, docstrings, PRD |
| Visualization | Professional | Publication-quality plots |
| Literature Review | Relevant | Citations where applicable |

## 10. Risks and Mitigation

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Ollama connection failure | Medium | High | Clear error messages, connectivity checks |
| Memory exhaustion | Low | Medium | Configurable dataset sizes |
| Model download failure | Low | Medium | Installation verification step |
| Inconsistent results | Low | High | Fixed random seeds, multiple runs |
| Platform incompatibility | Low | Medium | Support 3 platforms, test on each |

## 11. Future Enhancements

### 11.1 Potential Extensions

1. **Parameter Exploration**: Systematic variation of top-K, chunk sizes, models
2. **Alternative Vector DBs**: Support FAISS, Pinecone
3. **Additional Experiments**: Different noise types, context lengths
4. **Multi-hop Retrieval**: Chain-of-thought RAG
5. **Performance Optimization**: Multiprocessing for embeddings

### 11.2 Research Directions

1. Compare different embedding models
2. Analyze retrieval errors in detail
3. Test with different LLM models
4. Explore contextual retrieval techniques
5. Benchmark against commercial APIs

## 12. Acceptance Criteria

### 12.1 Functional Acceptance

- [ ] All three experiments run successfully
- [ ] Results are reproducible across runs
- [ ] Visualizations are generated correctly
- [ ] Jupyter notebook executes without errors
- [ ] All unit tests pass

### 12.2 Non-Functional Acceptance

- [ ] Code coverage ≥70%
- [ ] README is comprehensive and clear
- [ ] Installation works on all platforms
- [ ] Performance meets targets (<30 min)
- [ ] No secrets in version control

### 12.3 Academic Acceptance

- [ ] Demonstrates "lost in the middle" phenomenon
- [ ] Shows noise degradation effect
- [ ] Proves RAG solution effectiveness
- [ ] Includes statistical analysis
- [ ] Follows submission guidelines v2.0

## 13. Approval

**Prepared By**: Student, M.Sc. Computer Science
**Date**: December 5, 2025
**Status**: ✅ Complete

---

This PRD defines the complete requirements for the RAG research project, ensuring academic rigor combined with professional software engineering practices.
