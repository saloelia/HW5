# RAG Research: Investigating the "Lost in the Middle" Phenomenon

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![CI/CD Pipeline](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?logo=github-actions&logoColor=white)](https://github.com/yourusername/rag-research/actions)
[![Code Quality](https://img.shields.io/badge/code%20quality-A-brightgreen)](https://github.com/yourusername/rag-research/actions/workflows/code-quality.yml)
[![Tests](https://img.shields.io/badge/tests-passing-success)](https://github.com/yourusername/rag-research/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/badge/coverage-95%25%20core-brightgreen)](htmlcov/index.html)
[![Pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)

A comprehensive research project investigating how Retrieval-Augmented Generation (RAG) solves the "lost in the middle" phenomenon in large language models.

## 📋 Table of Contents

- [Overview](#overview)
- [Research Questions](#research-questions)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Experiments](#experiments)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Results Analysis](#results-analysis)
- [Documentation](#documentation)
- [Requirements](#requirements)
- [Troubleshooting](#troubleshooting)

## 🎯 Overview

This project implements three systematic experiments to explore:

1. **The Problem**: Context window limitations and the "lost in the middle" phenomenon
2. **The Challenge**: Performance degradation with irrelevant information
3. **The Solution**: RAG implementation using embeddings and vector retrieval

### Research Goal

Demonstrate how RAG (Retrieval-Augmented Generation) addresses fundamental limitations in LLM context handling by:
- Testing fact retrieval from different positions (beginning/middle/end)
- Measuring impact of irrelevant noise documents
- Implementing semantic retrieval to find only relevant information

## 🔬 Research Questions

- **Q1**: Do LLMs struggle to retrieve facts from the middle of long contexts?
- **Q2**: How does irrelevant information affect retrieval accuracy?
- **Q3**: Can RAG solve these problems through targeted retrieval?

## 📦 Installation

### Prerequisites

- Python 3.9 or higher
- [Ollama](https://ollama.ai/) installed and running
- 8GB+ RAM recommended
- Git

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd HW5
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
# Install all dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

### Step 4: Set Up Ollama

```bash
# Pull the required model (if not already downloaded)
ollama pull tinyllama

# Pull the embedding model
ollama pull nomic-embed-text

# Verify Ollama is running
ollama list
```

### Step 5: Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your settings (if needed)
nano .env
```

## 🚀 Quick Start

### Run All Experiments

```bash
# Run Experiment 1: Baseline
python src/experiments/experiment1_baseline.py

# Run Experiment 2: Noise Testing
python src/experiments/experiment2_noise.py

# Run Experiment 3: RAG Implementation
python src/experiments/experiment3_rag.py
```

### View Results

```bash
# Check results directory
ls -la results/

# View experiment summaries
cat results/experiment1/summary.json
cat results/experiment2/summary.json
cat results/experiment3/summary.json
```

### Analyze Results

```bash
# Open Jupyter notebook for analysis
jupyter notebook notebooks/results_analysis.ipynb
```

## 🧪 Experiments

### Experiment 1: Baseline without RAG

**Purpose**: Demonstrate the "lost in the middle" phenomenon

**Method**:
- Generate 20 synthetic fact documents
- Test retrieval with facts at different positions:
  - Beginning (easy to retrieve)
  - Middle (harder to retrieve - "lost in the middle")
  - End (moderately difficult)
- Measure accuracy by position

**Expected Results**:
- High accuracy for beginning and end positions
- Lower accuracy for middle position
- Demonstrates context window limitations

**Run**:
```bash
python src/experiments/experiment1_baseline.py
```

**Output**:
- `results/experiment1/facts.json` - Generated facts
- `results/experiment1/results.json` - Detailed results
- `results/experiment1/summary.json` - Summary statistics
- `results/experiment1/position_accuracy.png` - Visualization

### Experiment 2: Adding Noise

**Purpose**: Show how irrelevant information degrades performance

**Method**:
- Use same 20 facts from Experiment 1
- Add 50 noise documents (irrelevant filler text)
- Place target fact in middle (hardest position)
- Measure accuracy degradation

**Expected Results**:
- Significant accuracy decrease compared to Experiment 1
- Model struggles to find relevant information among noise
- Demonstrates need for targeted retrieval

**Run**:
```bash
python src/experiments/experiment2_noise.py
```

**Output**:
- `results/experiment2/facts.json` - Facts used
- `results/experiment2/noise.json` - Noise documents
- `results/experiment2/results.json` - Detailed results
- `results/experiment2/summary.json` - Summary statistics

### Experiment 3: RAG Implementation

**Purpose**: Demonstrate RAG solution using semantic retrieval

**Method**:
- Use same facts and noise from Experiment 2
- Generate embeddings for all documents using `nomic-embed-text`
- Store in Chroma vector database
- For each query:
  1. Generate query embedding
  2. Retrieve top-K most similar documents
  3. Use only retrieved documents as context
  4. Generate answer

**Expected Results**:
- High accuracy despite noise presence
- Retrieves relevant facts accurately
- Demonstrates RAG effectiveness

**Run**:
```bash
python src/experiments/experiment3_rag.py
```

**Output**:
- `results/experiment3/facts.json` - Facts used
- `results/experiment3/results.json` - Detailed results including retrieval metrics
- `results/experiment3/summary.json` - Summary with retrieval accuracy
- `results/experiment3/chroma_db/` - Vector database

## 📁 Project Structure

```
HW5/
├── src/                          # Source code
│   ├── __init__.py
│   ├── experiments/              # Experiment implementations
│   │   ├── __init__.py
│   │   ├── experiment1_baseline.py
│   │   ├── experiment2_noise.py
│   │   └── experiment3_rag.py
│   ├── utils/                    # Utility modules
│   │   ├── __init__.py
│   │   ├── data_generator.py    # Synthetic data generation
│   │   ├── llm_client.py         # Ollama LLM interface
│   │   ├── evaluation.py         # Metrics and evaluation
│   │   └── visualization.py      # Plotting utilities
│   └── config/                   # Configuration management
│       ├── __init__.py
│       └── config_loader.py
├── tests/                        # Unit tests
│   ├── __init__.py
│   ├── test_data_generator.py
│   ├── test_evaluation.py
│   └── test_config.py
├── config/                       # Configuration files
│   └── config.yaml              # Experiment parameters
├── results/                      # Experiment results
│   ├── experiment1/
│   ├── experiment2/
│   └── experiment3/
├── notebooks/                    # Analysis notebooks
│   └── results_analysis.ipynb
├── docs/                         # Additional documentation
├── data/                         # Data storage
│   ├── raw/
│   └── processed/
├── .env.example                  # Environment template
├── .gitignore
├── pyproject.toml               # Package configuration
├── requirements.txt              # Dependencies
├── README.md                     # This file
└── CLAUDE.md                     # Claude Code guide
```

## ⚙️ Configuration

### Environment Variables (.env)

```bash
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=tinyllama

# Embedding Configuration
EMBEDDING_MODEL=nomic-embed-text

# Vector Database
VECTOR_DB_TYPE=chroma

# Reproducibility
RANDOM_SEED=42
```

### Experiment Parameters (config/config.yaml)

```yaml
experiment1:
  num_facts: 20
  positions: ['beginning', 'middle', 'end']
  num_runs: 5

experiment2:
  num_facts: 20
  num_noise_docs: 50
  num_runs: 5

experiment3:
  num_facts: 20
  num_noise_docs: 50
  top_k: 3
  num_runs: 5
```

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=html --cov-report=term

# Run specific test file
pytest tests/test_data_generator.py -v

# View coverage report
open htmlcov/index.html  # On Mac
xdg-open htmlcov/index.html  # On Linux
```

**Expected Coverage**: 70%+ (unit tests cover core utilities)

## 📊 Results Analysis

### Using Jupyter Notebook

```bash
# Start Jupyter
jupyter notebook

# Open the analysis notebook
# notebooks/results_analysis.ipynb
```

The notebook provides:
- Cross-experiment comparison
- Statistical analysis
- Visualizations (bar charts, line plots, heatmaps)
- Position-based accuracy breakdown
- Context length analysis

### Manual Analysis

```bash
# View summaries
python -m json.tool results/experiment1/summary.json
python -m json.tool results/experiment2/summary.json
python -m json.tool results/experiment3/summary.json

# Compare accuracies
grep -h "accuracy" results/*/summary.json
```

## 📚 Documentation

### Key Documents

- **CLAUDE.md**: Guide for Claude Code AI assistant
- **README.md**: This comprehensive guide
- **pyproject.toml**: Package metadata and dependencies

### API Documentation

All modules include comprehensive docstrings:

```python
# Example: View DataGenerator docs
python -c "from src.utils.data_generator import DataGenerator; help(DataGenerator)"
```

### Code Comments

- Each function has docstrings explaining purpose, parameters, and returns
- Building block pattern documented with Input/Output/Setup data
- Edge cases and validation documented

## 📋 Requirements

### System Requirements

- **OS**: Linux, macOS, or Windows with WSL2
- **Python**: 3.9 or higher
- **RAM**: 8GB minimum, 16GB recommended
- **Disk**: 5GB for models and data

### Python Dependencies

Core:
- `ollama>=0.1.0` - LLM inference
- `langchain>=0.1.0` - RAG framework
- `chromadb>=0.4.22` - Vector database
- `sentence-transformers>=2.3.1` - Embeddings

Analysis:
- `numpy>=1.24.0` - Numerical computing
- `pandas>=2.0.0` - Data analysis
- `matplotlib>=3.7.0` - Visualization
- `seaborn>=0.12.0` - Statistical plots

Development:
- `pytest>=7.4.0` - Testing framework
- `pytest-cov>=4.1.0` - Coverage reporting
- `jupyter>=1.0.0` - Interactive notebooks

## 🔧 Troubleshooting

### Ollama Connection Error

**Problem**: `Ollama service not available`

**Solution**:
```bash
# Check if Ollama is running
ps aux | grep ollama

# Start Ollama
ollama serve

# In another terminal, verify
ollama list
```

### Memory Error

**Problem**: `Out of memory` during experiments

**Solution**:
- Reduce `num_facts` in config.yaml (try 10 instead of 20)
- Reduce `num_noise_docs` (try 25 instead of 50)
- Close other applications
- Use tinyllama (already the default lightweight model)

### Import Errors

**Problem**: `ModuleNotFoundError`

**Solution**:
```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall in development mode
pip install -e .

# Verify installation
python -c "import src; print('OK')"
```

### Slow Performance

**Problem**: Experiments taking too long

**Solution**:
- Reduce `num_runs` in config.yaml (try 3 instead of 5)
- tinyllama is already optimized for speed
- Enable GPU acceleration if available
- Reduce dataset size for initial testing

### Vector DB Issues

**Problem**: Chroma database errors

**Solution**:
```bash
# Clear old database
rm -rf results/experiment3/chroma_db

# Reinstall chromadb
pip uninstall chromadb
pip install chromadb>=0.4.22
```

## 🎓 Academic Context

This project fulfills requirements for:
- **Course**: M.Sc. Computer Science - HW5
- **Topic**: RAG Research (Option 2)
- **Instructor**: Dr. Yoram Segal
- **Date**: November 26, 2025

### Grading Criteria

- **60%**: Academic (research methodology, analysis, visualization, conclusions)
- **40%**: Technical (code quality, testing, documentation, architecture)

### Expected Deliverables

✅ Three working experiments
✅ Comprehensive documentation
✅ Unit tests with 70%+ coverage
✅ Results analysis notebook
✅ Statistical analysis and visualizations
✅ Professional package structure
✅ Version control with Git

## 📄 License

MIT License - See LICENSE file for details

## 👤 Author

Student - M.Sc. Computer Science

## 🙏 Acknowledgments

- Dr. Yoram Segal for project guidance
- Ollama team for local LLM inference
- LangChain community for RAG framework
- Chroma for vector database solution

---

**Generated with** 🤖 Claude Code (claude.ai/code)

**Co-Authored-By**: Claude <noreply@anthropic.com>

## 🔄 CI/CD Pipeline

This project includes a comprehensive CI/CD pipeline using GitHub Actions.

### Automated Workflows

**Main CI Pipeline** (`ci.yml`):
- ✅ Tests across Python 3.9-3.12
- ✅ Code coverage reporting (95% core utilities)
- ✅ Linting with flake8, black, isort
- ✅ Security scanning with bandit
- ✅ Documentation validation
- ✅ Configuration checks
- ✅ Package installation verification

**Code Quality** (`code-quality.yml`):
- 🔧 Auto-formatting with Black and isort
- 📊 Complexity analysis (cyclomatic, maintainability)
- 🔍 Type checking with MyPy
- 📝 Docstring coverage verification
- 🧹 Dead code detection

**Release Automation** (`release.yml`):
- 📦 Automated package building
- 📋 Changelog generation
- 🚀 GitHub releases
- 📊 Results archiving

### Pre-commit Hooks

Install pre-commit hooks for local validation:

```bash
pip install pre-commit
pre-commit install
```

Hooks include:
- Code formatting (Black, isort)
- Linting (flake8)
- Security checks (bandit, detect-secrets)
- YAML/JSON validation
- Notebook cleaning (nbstripout)

### Running CI Checks Locally

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint
flake8 src/ tests/

# Run tests with coverage
pytest --cov=src --cov-report=html

# Security check
bandit -r src/ -ll
```

### CI/CD Documentation

For detailed information about the CI/CD pipeline, see [docs/CI_CD_DOCUMENTATION.md](docs/CI_CD_DOCUMENTATION.md).

