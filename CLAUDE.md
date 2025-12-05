# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Master's degree Computer Science project repository for **HW5 - Option 2: RAG (Retrieval-Augmented Generation) Laboratory Experiment**. The project investigates the "lost in the middle" phenomenon in language models and demonstrates how RAG techniques solve context window and information retrieval problems.

## Assignment Context

**Assignment**: Laboratory experiment exploring RAG research (Option 2, Exercise 5)
**Due Date**: November 26, 2025
**Instructor**: Dr. Yoram Segal

### Research Goal

Conduct systematic experiments to investigate:
1. **The Problem** - Context window size and relevance issues ("lost in the middle")
2. **The Baseline** - Noise and irrelevance issues
3. **The Solution** - RAG implementation with embeddings and vector retrieval

### Experiment Structure

The project includes 3 sub-experiments:
1. **Experiment 1**: "Classic" experiment without RAG - testing fact retrieval from different positions (beginning/middle/end)
2. **Experiment 2**: Adding noise - examining how irrelevant information affects performance
3. **Experiment 3**: RAG implementation using embeddings, vector database, and retrieval

## Required Technologies

- **Ollama**: Local LLM inference (use `ollama.generate` or `ollama.chat`)
- **LangChain**: RAG framework components (EmbeddingModels, Chroma, Chain, Retriever)
- **Embeddings**: Use nomic-embed-text (Ollama) or Sentence Transformers (LangChain)
- **Vector DB**: FAISS or Chroma for storage and retrieval

## Key Development Guidelines

### Experiment Implementation

1. **Synthetic Data Creation**: Generate 20-30 simple fact documents (e.g., "Paris is the capital of France")
2. **Position Testing**: Check if models retrieve facts from beginning/middle/end positions
3. **Noise Addition**: Add irrelevant filler documents to test degradation
4. **RAG Pipeline**:
   - Generate embeddings for each fact
   - Build Vector DB (FAISS/Chroma)
   - Retrieve relevant facts for queries
   - Send only relevant context to LLM

### Analysis Requirements

**Parameter Exploration**: Conduct systematic sensitivity analysis varying parameters one-at-a-time (OAT), documenting:
- Parameter values tested
- Impact on accuracy/performance
- Statistical validation through multiple runs

**Results Notebook**: Create Jupyter notebook with:
- Experiment tables showing all configurations and results
- Visualizations (line charts, heatmaps, sensitivity plots, box plots)
- Statistical analysis with LaTeX mathematical notation
- References to academic literature

### Results Presentation

Must include:
- Comparison tables across all 3 experiments
- Visual charts showing trends and performance metrics
- Statistical analysis of results
- Conclusions drawn from experiments

## Documentation Standards

All documentation must follow academic M.Sc. standards from software_submission_guidelines.pdf:

### Required Documentation

1. **README.md**: Comprehensive guide including installation, usage, workflow demonstrations
2. **PRD (Product Requirements Document)**: Problem description, target users, success metrics, functional/non-functional requirements
3. **Architecture Documentation**: System diagrams (C4 Model, UML), deployment architecture, API contracts

### Code Quality

- **Modular structure**: Separate concerns (data, code, tests, results, docs, config)
- **Code comments**: Docstrings for all classes/modules explaining purpose, parameters, returns
- **DRY principle**: No duplicate code
- **Error handling**: Validate inputs, provide clear error messages
- **Type hints**: Use where appropriate

### Testing

- **Unit tests**: Minimum 70-80% code coverage
- **Edge cases**: Test boundary conditions
- **Validation**: Comprehensive input validation
- **Test documentation**: Expected outcomes documented

## Project Structure

Expected directory organization:

```
HW5/
├── src/                    # Source code
│   ├── experiments/        # Experiment implementations
│   ├── utils/              # Helper functions
│   └── config/             # Configuration code
├── tests/                  # Unit and integration tests
├── data/                   # Synthetic fact documents
├── results/                # Experiment results
├── notebooks/              # Analysis notebooks
├── docs/                   # Additional documentation
├── config/                 # Configuration files
├── README.md
├── requirements.txt
└── .gitignore
```

## Configuration Management

- **Separate from code**: Use config files (JSON, YAML, .env)
- **Example files**: Provide `example.env` with default values
- **No secrets**: Never commit API keys - use environment variables via `os.environ.get()`
- **Security**: Add sensitive files to `.gitignore`

## Version Control with Git

- **Clear commits**: Descriptive commit messages explaining changes
- **Branching**: Use branches for new features
- **No secrets**: Ensure `.gitignore` prevents committing sensitive data
- **Tagging**: Tag major versions

## Academic Grading Criteria

This project will be evaluated on:
- **60%**: Academic criteria (research quality, methodology, analysis, literature references, visualization)
- **40%**: Technical criteria (code quality, documentation, testing, architecture, best practices)

### Critical Technical Requirements (Chapters 13-17)

1. **Package Organization**: Proper `pyproject.toml`/`setup.py`, `__init__.py` files, organized directory structure
2. **Multiprocessing/Multithreading**: Appropriate use for CPU-bound vs I/O-bound operations with thread safety
3. **Building Blocks Design**: Modular components with clear input/output/setup data, single responsibility, validation

## Common Commands

Since this is a new repository, establish these patterns:

**Environment Setup**:
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Linux/WSL

# Install dependencies
pip install -r requirements.txt
```

**Run Experiments**:
```bash
# Run individual experiments
python src/experiments/experiment1_baseline.py
python src/experiments/experiment2_noise.py
python src/experiments/experiment3_rag.py
```

**Testing**:
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=src tests/
```

**Analysis**:
```bash
# Launch Jupyter for results analysis
jupyter notebook notebooks/results_analysis.ipynb
```

## Important Notes

- This is academic research work - maintain rigorous documentation and reproducibility
- All experiments should be repeatable with documented random seeds
- Statistical significance is important - run experiments multiple times
- Code must meet both academic and professional software engineering standards
- The "lost in the middle" phenomenon is the core research question
- RAG implementation should demonstrably solve the identified problems

## References

Key references from assignment materials:
- Software submission guidelines (software_submission_guidelines.pdf)
- RAG laboratory instructions (option-2-lab-rag.pdf)
- ISO/IEC 25010:2011 software quality standards
- Nielsen's usability heuristics for user interfaces
