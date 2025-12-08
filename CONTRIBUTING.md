# Contributing to RAG Research Project

Thank you for your interest in contributing to this RAG research project! This document provides guidelines for contributing.

## Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/YOUR-USERNAME/rag-research.git
cd rag-research
```

### 2. Set Up Development Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e ".[dev]"  # Install with development dependencies
```

### 3. Install Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit

# Install the git hooks
pre-commit install

# (Optional) Run against all files to check
pre-commit run --all-files
```

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b bugfix/issue-number-description
```

Branch naming conventions:
- `feature/` - New features
- `bugfix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions or modifications

### 2. Make Your Changes

Follow these guidelines:

#### Code Style
- **Line length**: 100 characters maximum
- **Formatting**: Use Black (`black src/ tests/`)
- **Import sorting**: Use isort (`isort src/ tests/`)
- **Linting**: Pass flake8 checks (`flake8 src/ tests/`)

#### Documentation
- **Docstrings**: Every function, class, and module
- **Type hints**: Use for function parameters and returns
- **Comments**: Explain complex logic, not obvious code
- **Building blocks**: Document Input/Output/Setup data

#### Testing
- **Unit tests**: For all new functions/classes
- **Coverage**: Maintain or improve coverage (target: 70%+)
- **Test naming**: `test_<function_name>_<scenario>`
- **Assertions**: Clear, specific assertions

### 3. Run Tests Locally

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_data_generator.py -v

# Run tests for a specific function
pytest tests/test_data_generator.py::TestDataGenerator::test_generate_facts_valid -v
```

### 4. Check Code Quality

```bash
# Format code
black src/ tests/

# Sort imports
isort src/ tests/

# Lint code
flake8 src/ tests/

# Type check (optional)
mypy src/ --ignore-missing-imports

# Security check
bandit -r src/ -ll
```

### 5. Commit Your Changes

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```bash
git add .
git commit -m "feat: add new parameter exploration feature"
```

Commit message format:
```
<type>(<scope>): <subject>

<body>

<footer>
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `style`: Code style (formatting, no logic change)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

Examples:
```bash
git commit -m "feat(experiments): add parameter sweep for top-K values"
git commit -m "fix(data-generator): ensure deterministic fact generation"
git commit -m "docs(readme): update installation instructions"
git commit -m "test(evaluator): add edge case tests for empty predictions"
```

### 6. Push and Create Pull Request

```bash
# Push to your fork
git push origin feature/your-feature-name
```

Then:
1. Go to GitHub and create a Pull Request
2. Fill out the PR template
3. Wait for CI/CD checks to pass
4. Request review from maintainers

## Pull Request Guidelines

### PR Title
Follow the same format as commit messages:
```
feat: add parameter exploration analysis
fix: resolve deterministic generation bug
```

### PR Description Template

```markdown
## Description
Brief description of what this PR does.

## Type of Change
- [ ] Bug fix (non-breaking change fixing an issue)
- [ ] New feature (non-breaking change adding functionality)
- [ ] Breaking change (fix or feature causing existing functionality to change)
- [ ] Documentation update

## Changes Made
- Change 1
- Change 2
- Change 3

## Testing
- [ ] Unit tests added/updated
- [ ] All tests passing locally
- [ ] Code coverage maintained or improved

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Tests added proving fix/feature works
- [ ] Dependent changes merged and published
```

### Code Review Process

1. **Automated Checks**: CI/CD must pass
   - Tests (Python 3.9-3.12)
   - Linting (flake8, black, isort)
   - Security (bandit)
   - Documentation checks

2. **Manual Review**: At least one approval required
   - Code quality
   - Test coverage
   - Documentation
   - Adherence to guidelines

3. **Merge**: Squash and merge after approval

## Coding Standards

### Python Style Guide

Follow [PEP 8](https://pep8.org/) with these additions:

#### Imports
```python
# Standard library
import os
from pathlib import Path

# Third-party
import numpy as np
import pandas as pd
from langchain.vectorstores import Chroma

# Local
from src.utils.data_generator import DataGenerator
from src.config.config_loader import ConfigLoader
```

#### Docstrings
Use Google-style docstrings:

```python
def generate_facts(num_facts: int, seed: int = 42) -> List[Dict[str, str]]:
    """
    Generate synthetic fact documents.

    Args:
        num_facts: Number of facts to generate (1-100)
        seed: Random seed for reproducibility (default: 42)

    Returns:
        List of dictionaries containing fact data with keys:
            - id: int - Unique fact identifier
            - text: str - The factual statement
            - question: str - Question about the fact
            - answer: str - Expected answer

    Raises:
        ValueError: If num_facts is not in range [1, 100]
        TypeError: If inputs are not of correct type

    Example:
        >>> generator = DataGenerator(seed=42)
        >>> facts = generator.generate_facts(5)
        >>> len(facts)
        5
    """
```

#### Type Hints
```python
from typing import List, Dict, Optional, Union

def process_results(
    results: List[Dict[str, Any]],
    filter_func: Optional[Callable] = None
) -> Dict[str, float]:
    """Process experiment results."""
    ...
```

### Building Blocks Pattern

Every utility module should document:

```python
class MyUtility:
    """
    Brief description.

    Input Data:
    - param1: type - description and valid range
    - param2: type - description and constraints

    Output Data:
    - return_value: type - description and format

    Setup Data:
    - config_param: type - default value and purpose
    """
```

## Testing Standards

### Test Structure

```python
import pytest
from src.utils.my_module import MyClass

class TestMyClass:
    """Test suite for MyClass."""

    def setup_method(self):
        """Set up test fixtures."""
        self.instance = MyClass()

    def test_basic_functionality(self):
        """Test that basic usage works."""
        result = self.instance.method()
        assert result is not None

    def test_edge_case_empty_input(self):
        """Test behavior with empty input."""
        with pytest.raises(ValueError):
            self.instance.method([])

    @pytest.mark.parametrize("input,expected", [
        (1, 2),
        (2, 4),
        (3, 6),
    ])
    def test_multiple_inputs(self, input, expected):
        """Test with various inputs."""
        assert self.instance.double(input) == expected
```

### Coverage Requirements

- **Core utilities**: 95%+ coverage
- **Experiments**: Not required (but encouraged)
- **Edge cases**: Must be tested
- **Error handling**: Must be tested

## Documentation Standards

### README Updates

When adding features, update:
- Table of contents
- Installation steps (if changed)
- Usage examples
- Configuration options

### ADR (Architecture Decision Records)

For significant decisions, create an ADR:

```markdown
# ADR-NNN: Title

**Status**: Proposed/Accepted/Deprecated
**Date**: YYYY-MM-DD

## Context
What is the issue we're facing?

## Decision
What did we decide?

## Consequences
What are the positive and negative impacts?

## Alternatives
What other options were considered?
```

## Git Workflow

### Branch Strategy

- `master`/`main`: Production-ready code
- `develop`: Integration branch for features
- `feature/*`: New features
- `bugfix/*`: Bug fixes
- `hotfix/*`: Urgent production fixes

### Commit Guidelines

**Good commits**:
```bash
feat(rag): implement hybrid search with BM25 and semantic retrieval

- Add BM25 scorer for keyword matching
- Combine scores with weighted average
- Update tests and documentation
```

**Bad commits**:
```bash
fixed stuff
wip
asdf
small changes
```

### Semantic Versioning

We follow [SemVer](https://semver.org/):

- **MAJOR** (1.0.0): Breaking changes
- **MINOR** (0.1.0): New features, backward compatible
- **PATCH** (0.0.1): Bug fixes, backward compatible

## Issue Reporting

### Bug Reports

Use the bug report template:

```markdown
**Describe the bug**
Clear description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Run command '...'
2. See error

**Expected behavior**
What you expected to happen.

**Environment**
- OS: [e.g., Ubuntu 22.04]
- Python version: [e.g., 3.12.3]
- Package version: [e.g., 1.0.0]

**Additional context**
Any other relevant information.
```

### Feature Requests

```markdown
**Is your feature request related to a problem?**
Description of the problem.

**Describe the solution you'd like**
Clear description of desired functionality.

**Describe alternatives you've considered**
Other approaches you've thought about.

**Additional context**
Any other relevant information.
```

## Getting Help

- **Documentation**: Check docs/ folder
- **Issues**: Search existing issues on GitHub
- **Discussions**: Use GitHub Discussions for questions
- **Contact**: Open an issue for project-specific questions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing!** 🎉

Every contribution, no matter how small, is valued and appreciated.
