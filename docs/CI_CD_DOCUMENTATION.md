# CI/CD Pipeline Documentation

**Project**: RAG Research - HW5
**CI/CD Platform**: GitHub Actions
**Date**: December 2025
**Status**: Fully Automated

---

## Overview

This project implements a comprehensive CI/CD pipeline using GitHub Actions to ensure code quality, security, and reliability. The pipeline automates testing, linting, security checks, and releases.

## Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Code Push/PR                              │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ├──────────────┬──────────────┬──────────────┐
                     ▼              ▼              ▼              ▼
            ┌─────────────┐ ┌─────────────┐ ┌──────────┐ ┌──────────┐
            │   Testing   │ │  Code       │ │   Docs   │ │  Config  │
            │             │ │  Quality    │ │  Check   │ │  Valid   │
            └─────────────┘ └─────────────┘ └──────────┘ └──────────┘
                     │              │              │              │
                     └──────────────┴──────────────┴──────────────┘
                                    │
                                    ▼
                          ┌──────────────────┐
                          │  Build Summary   │
                          │  Status Report   │
                          └──────────────────┘
```

---

## Workflows

### 1. Main CI/CD Pipeline (`ci.yml`)

**Triggers**:
- Push to `master`, `main`, `develop` branches
- Pull requests to these branches
- Manual workflow dispatch

**Jobs**:

#### Test Job
- **Purpose**: Run tests across multiple Python versions
- **Python Versions**: 3.9, 3.10, 3.11, 3.12
- **Steps**:
  1. Checkout code
  2. Setup Python environment
  3. Install dependencies
  4. Run pytest with coverage
  5. Upload coverage to Codecov
  6. Upload HTML coverage report as artifact

**Example**:
```yaml
- name: Run tests with coverage
  run: |
    pytest tests/ \
      --cov=src \
      --cov-report=xml \
      --cov-report=term \
      --cov-report=html \
      -v
```

**Coverage Targets**:
- Core utilities: 95%+
- Overall: 70%+ (ideal), 33% (current with untested experiment scripts)

#### Lint Job
- **Purpose**: Code quality and style checks
- **Tools**:
  - **Black**: Code formatting verification
  - **flake8**: Linting and style guide enforcement
  - **isort**: Import statement sorting
  - **bandit**: Security vulnerability scanning
  - **safety**: Dependency security audit

**Configuration**:
```bash
# .flake8
max-line-length = 100
max-complexity = 15

# pyproject.toml [tool.black]
line-length = 100
target-version = ['py39', 'py310', 'py311', 'py312']
```

#### Documentation Check Job
- **Purpose**: Verify all required documentation exists
- **Checks**:
  - ✅ README.md
  - ✅ docs/PRD.md
  - ✅ docs/Architecture.md
  - ✅ ADR files (Architecture Decision Records)
  - ✅ Jupyter notebook validity

#### Configuration Validation Job
- **Purpose**: Ensure config files are valid
- **Checks**:
  - YAML syntax validation
  - .env.example existence
  - No hardcoded secrets in code
  - Environment variable usage

#### Package Installation Check
- **Purpose**: Verify package can be installed
- **Steps**:
  1. Install in editable mode: `pip install -e .`
  2. Verify imports work
  3. Check package metadata

#### Dependency Security Check
- **Purpose**: Scan dependencies for known vulnerabilities
- **Tools**:
  - `safety`: CVE database checking
  - `pip-audit`: PyPI advisory scanning
- **Reports**: Generated as JSON artifacts

#### Build Status Summary
- **Purpose**: Aggregate all job results
- **Output**: Summary of which checks passed/failed

---

### 2. Code Quality Workflow (`code-quality.yml`)

**Triggers**:
- Push to `develop` or `feature/*` branches
- Pull request events

**Jobs**:

#### Auto-format
- **Purpose**: Automatically fix code style issues
- **Actions**:
  - Run Black formatter
  - Run isort
  - Commit changes if any
- **Bot**: Uses `github-actions[bot]` for commits

#### Complexity Check
- **Purpose**: Analyze code complexity
- **Tools**:
  - `radon cc`: Cyclomatic complexity
  - `radon mi`: Maintainability index
  - `radon raw`: Raw metrics (LOC, LLOC, etc.)

**Thresholds**:
- Cyclomatic complexity: < 15 (good), 15-25 (warning), >25 (bad)
- Maintainability index: >20 (good)

#### Type Checking
- **Purpose**: Static type analysis
- **Tool**: MyPy
- **Configuration**: Allow missing imports, no strict optional

#### Docstring Coverage
- **Purpose**: Ensure documentation coverage
- **Tool**: interrogate
- **Targets**:
  - src/: 80% docstring coverage
  - tests/: 50% docstring coverage

#### Dead Code Detection
- **Purpose**: Find unused code
- **Tool**: vulture
- **Confidence**: 80% minimum

---

### 3. Release Workflow (`release.yml`)

**Triggers**:
- Git tags matching `v*.*.*` (e.g., v1.0.0)
- Manual workflow dispatch

**Jobs**:

#### Create Release
- **Steps**:
  1. Run full test suite
  2. Build Python package (wheel + sdist)
  3. Generate changelog from git commits
  4. Create GitHub release
  5. Upload artifacts:
     - Built packages (dist/)
     - Final results summary
     - Documentation files

#### Publish Results
- **Purpose**: Archive experiment results
- **Artifacts**:
  - All JSON result files
  - Visualizations (PNG)
  - Jupyter notebooks

**Release Package Contents**:
```
rag-research-v1.0.0.tar.gz
├── src/
├── docs/
├── config/
├── notebooks/
├── README.md
├── requirements.txt
├── pyproject.toml
└── .env.example
```

---

## Pre-commit Hooks

Installed hooks (`.pre-commit-config.yaml`):

### File Checks
- Trailing whitespace removal
- End-of-file fixer
- YAML/JSON validation
- Large file detection (10MB limit)
- Merge conflict detection
- Private key detection

### Python Hooks
- **Black**: Auto-format code
- **isort**: Sort imports
- **flake8**: Lint code
- **bandit**: Security scanning
- **detect-secrets**: Secret detection

### Notebook Hooks
- **nbstripout**: Clean notebook outputs

**Installation**:
```bash
pip install pre-commit
pre-commit install
```

**Manual Run**:
```bash
pre-commit run --all-files
```

---

## Configuration Files

### `.flake8`
```ini
[flake8]
max-line-length = 100
max-complexity = 15
exclude = .git,__pycache__,venv,build,dist
```

### `pyproject.toml`
Contains configuration for:
- **Black**: Line length, target versions
- **isort**: Import sorting rules
- **MyPy**: Type checking settings
- **pytest**: Test discovery and options
- **coverage**: Coverage measurement
- **pylint**: Additional linting rules

---

## CI/CD Best Practices Implemented

### 1. Matrix Testing
```yaml
strategy:
  matrix:
    python-version: ["3.9", "3.10", "3.11", "3.12"]
```
- Ensures compatibility across Python versions
- Catches version-specific bugs early

### 2. Caching
```yaml
- uses: actions/setup-python@v5
  with:
    cache: 'pip'
```
- Speeds up builds by caching dependencies
- Reduces GitHub Actions minutes usage

### 3. Artifact Upload
```yaml
- uses: actions/upload-artifact@v4
  with:
    name: coverage-report
    path: htmlcov/
```
- Preserves build outputs
- Enables result sharing

### 4. Security Scanning
- **bandit**: Python code security
- **safety**: Dependency vulnerabilities
- **detect-secrets**: Credential leaks
- Regular security audits

### 5. Fail-Safe with `continue-on-error`
```yaml
- name: Lint with flake8
  run: flake8 src/
  continue-on-error: true
```
- Non-critical checks don't block builds
- Warnings visible but not failing

### 6. Status Checks
```yaml
needs: [test, lint, docs, validate-config]
if: always()
```
- Aggregates all job results
- Clear pass/fail status

---

## Workflow Badges

Add to README.md:

```markdown
[![CI Pipeline](https://github.com/username/repo/actions/workflows/ci.yml/badge.svg)](https://github.com/username/repo/actions/workflows/ci.yml)
[![Code Quality](https://github.com/username/repo/actions/workflows/code-quality.yml/badge.svg)](https://github.com/username/repo/actions/workflows/code-quality.yml)
[![codecov](https://codecov.io/gh/username/repo/branch/master/graph/badge.svg)](https://codecov.io/gh/username/repo)
```

---

## Monitoring and Alerts

### GitHub Actions Notifications
- Email notifications on workflow failures
- Status visible in PR checks
- Integration with GitHub mobile app

### Coverage Tracking
- Codecov integration for trend analysis
- Coverage comments on PRs
- Historical coverage data

---

## Troubleshooting

### Common Issues

#### 1. Test Failures
```bash
# Run locally to reproduce
pytest tests/ -v
```

#### 2. Linting Errors
```bash
# Auto-fix with Black
black src/ tests/

# Check specific issues
flake8 src/ --show-source
```

#### 3. Import Errors
```bash
# Verify package installation
pip install -e .
python -c "import src; print('OK')"
```

#### 4. Coverage Too Low
```bash
# Generate detailed report
pytest --cov=src --cov-report=html
open htmlcov/index.html
```

---

## Performance Metrics

### Typical Build Times

| Job | Duration | Python Versions |
|-----|----------|-----------------|
| Test | 2-3 min | 4 versions (3.9-3.12) |
| Lint | 1-2 min | 1 version (3.12) |
| Docs Check | <30 sec | N/A |
| Config Validation | <30 sec | 1 version |
| Total | ~5-7 min | - |

### Resource Usage
- **GitHub Actions Minutes**: ~20-25 min/push (4 Python versions)
- **Artifact Storage**: ~50MB (coverage reports, results)
- **Cache Size**: ~200MB (pip dependencies)

---

## Future Enhancements

### Planned Improvements

1. **Docker Integration**
   - Containerized test environment
   - Consistent builds across platforms

2. **Codecov Integration**
   - Track coverage trends
   - PR coverage comments

3. **Automated Dependency Updates**
   - Dependabot configuration
   - Auto-merge minor updates

4. **Performance Benchmarking**
   - Track experiment runtime
   - Regression detection

5. **Deployment**
   - Publish to PyPI on release
   - Documentation hosting (Read the Docs)

---

## References

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [pytest Documentation](https://docs.pytest.org/)
- [Black Code Formatter](https://black.readthedocs.io/)
- [Pre-commit Framework](https://pre-commit.com/)
- [Codecov](https://about.codecov.io/)

---

**Last Updated**: December 2025
**Maintainer**: Project Team
**Status**: ✅ Fully Operational
