# Contributing to Jany23 TruthKit

Thank you for your interest in contributing to the Jany23 TruthKit application framework! This document provides guidelines and instructions for contributing.

## Table of Contents
1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [Contributing Process](#contributing-process)
5. [Coding Standards](#coding-standards)
6. [Testing Guidelines](#testing-guidelines)
7. [Documentation](#documentation)
8. [Pull Request Process](#pull-request-process)

---

## Code of Conduct

### Our Pledge
We are committed to providing a welcoming and inclusive environment for all contributors. We expect:
- Respectful communication
- Constructive feedback
- Collaboration over competition
- Focus on the project's best interests

### Unacceptable Behavior
- Harassment or discriminatory language
- Personal attacks
- Trolling or inflammatory comments
- Publishing others' private information

---

## Getting Started

### Prerequisites
- Python 3.8 or higher
- Git
- Basic understanding of TruthKit concepts
- Familiarity with virtual environments

### Areas to Contribute
- **Bug Fixes**: Fix reported issues
- **New Features**: Implement new capabilities
- **Tests**: Increase test coverage
- **Documentation**: Improve documentation
- **Performance**: Optimize existing code
- **Security**: Enhance security measures

---

## Development Setup

### 1. Fork and Clone Repository
```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR_USERNAME/jan23.git
cd jan23
```

### 2. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
# Install runtime dependencies
pip install -r requirements.txt

# Install test dependencies
pip install -r requirements-test.txt
```

### 4. Configure Development Environment
```bash
# Copy config template
cp algchain/micro_algs/raw_gpt_engine/config.ini.example \
   algchain/micro_algs/raw_gpt_engine/config.ini

# Edit config.ini with your API keys
```

### 5. Verify Setup
```bash
# Run tests to verify setup
pytest tests/ -v

# Run specific test
python test_all.py
```

---

## Contributing Process

### 1. Find an Issue
- Check the [Issues](https://github.com/panamantis/jan23/issues) page
- Look for issues tagged `good first issue` or `help wanted`
- Comment on the issue to express interest

### 2. Create a Branch
```bash
# Update main branch
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/your-feature-name
# or
git checkout -b fix/issue-number-description
```

### Branch Naming Conventions:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `test/` - Test additions/improvements
- `refactor/` - Code refactoring
- `perf/` - Performance improvements

### 3. Make Changes
- Write code following [Coding Standards](#coding-standards)
- Add tests for new functionality
- Update documentation as needed
- Commit frequently with clear messages

### 4. Test Your Changes
```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_vworlds.py -v

# Check coverage
pytest tests/ --cov=. --cov-report=html

# Run linter
pylint **/*.py

# Format code
black .
isort .
```

### 5. Commit Changes
```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "feat: Add virtual world cloning functionality"
```

#### Commit Message Format:
```
<type>: <subject>

<body>

<footer>
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Test additions/changes
- `refactor`: Code refactoring
- `perf`: Performance improvement
- `chore`: Build/tooling changes

**Example**:
```
feat: Add VWorld cloning functionality

Implement clone_vworld() method in VWORLD_ADMIN that creates
a deep copy of an existing virtual world with new UUID.

Closes #42
```

### 6. Push to Your Fork
```bash
git push origin feature/your-feature-name
```

### 7. Create Pull Request
- Go to your fork on GitHub
- Click "New Pull Request"
- Fill out the PR template
- Link related issues

---

## Coding Standards

### Python Style Guide
Follow [PEP 8](https://peps.python.org/pep-0008/) with these specifics:

#### Code Formatting
```python
# Use 4 spaces for indentation
# Maximum line length: 100 characters
# Use blank lines to separate logical sections

class MyClass:
    """Class docstring."""

    def __init__(self, name):
        """Initialize instance."""
        self.name = name

    def my_method(self, param1, param2):
        """Method docstring.

        Args:
            param1: Description of param1
            param2: Description of param2

        Returns:
            Description of return value
        """
        result = param1 + param2
        return result
```

#### Naming Conventions
- **Classes**: `PascalCase` (e.g., `VirtualWorld`, `AlgorithmChain`)
- **Functions/Methods**: `snake_case` (e.g., `query_world`, `execute_algorithm`)
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `MAX_RETRY_ATTEMPTS`)
- **Private**: Prefix with `_` (e.g., `_internal_method`)

#### Imports
```python
# Standard library imports
import os
import sys

# Third-party imports
import flask
from sqlitedict import SqliteDict

# Local application imports
from VWORLD import A_VWORLD
from CCM import A_CCM
```

#### Documentation
```python
def calculate_metrics(vworld, include_ccms=True):
    """Calculate metrics for a virtual world.

    This function computes various metrics including CCM count,
    capability distribution, and activity levels.

    Args:
        vworld (A_VWORLD): The virtual world to analyze
        include_ccms (bool): Whether to include CCM-level metrics

    Returns:
        dict: Dictionary containing metric names and values
            {
                'ccm_count': int,
                'capabilities': list,
                'activity_score': float
            }

    Raises:
        ValueError: If vworld is None or invalid
        TypeError: If vworld is not an A_VWORLD instance

    Example:
        >>> vworld = admin.query_world('test')
        >>> metrics = calculate_metrics(vworld)
        >>> print(metrics['ccm_count'])
        5
    """
    if not isinstance(vworld, A_VWORLD):
        raise TypeError("vworld must be an A_VWORLD instance")

    # Implementation
    return metrics
```

### Type Hints
Use type hints for function signatures:
```python
from typing import List, Dict, Optional

def process_ccms(ccms: List[A_CCM]) -> Dict[str, any]:
    """Process CCMs and return summary."""
    return {}

def get_vworld(vworld_id: str) -> Optional[A_VWORLD]:
    """Get VWorld by ID, return None if not found."""
    return None
```

### Error Handling
```python
# Good: Specific exception handling
try:
    vworld = admin.get_VWORLD(vworld_id)
except KeyError:
    logger.error(f"VWorld {vworld_id} not found")
    raise VWorldNotFoundError(f"VWorld {vworld_id} not found")
except Exception as e:
    logger.exception("Unexpected error loading VWorld")
    raise

# Bad: Bare except
try:
    vworld = admin.get_VWORLD(vworld_id)
except:
    pass
```

---

## Testing Guidelines

### Test Structure
```python
import pytest
from VWORLD import VWORLD_ADMIN

class TestVWorldOperations:
    """Test VWorld operations."""

    def test_create_vworld(self, vworld_admin):
        """Test VWorld creation."""
        # Arrange
        name = 'test_world'

        # Act
        vworld = vworld_admin.query_world(name=name)

        # Assert
        assert vworld is not None
        assert vworld.name == name

    def test_vworld_persistence(self, vworld_admin, test_ccm):
        """Test VWorld save and load."""
        # Arrange
        vworld = vworld_admin.query_world(name='persist_test')
        vworld.add_ccm(test_ccm)

        # Act
        vworld_admin.save_VWORLD(vworld)
        loaded = vworld_admin.get_VWORLD(vworld.id)

        # Assert
        assert loaded.id == vworld.id
        assert len(loaded.ccms) == 1
```

### Test Requirements
1. **Arrange-Act-Assert**: Use AAA pattern
2. **Descriptive Names**: Test names describe what they test
3. **One Concept**: Test one concept per test
4. **Independent**: Tests should be independent
5. **Fast**: Keep tests fast (<1s when possible)
6. **Use Fixtures**: Use pytest fixtures for setup

### Coverage Requirements
- **New Code**: 100% coverage for new code
- **Bug Fixes**: Add test that reproduces bug
- **Minimum**: Don't decrease overall coverage

### Running Tests
```bash
# All tests
pytest tests/ -v

# Specific markers
pytest tests/ -m unit
pytest tests/ -m integration

# With coverage
pytest tests/ --cov=. --cov-report=html

# Failed tests only
pytest tests/ --lf
```

---

## Documentation

### Code Documentation
- **Docstrings**: All public functions and classes
- **Inline Comments**: Complex logic only
- **Type Hints**: All function signatures

### External Documentation
- **README Updates**: Update if behavior changes
- **Architecture Doc**: Update for architectural changes
- **API Docs**: Update OpenAPI spec for API changes

### Documentation Style
```python
def complex_function(param1: str, param2: int = 0) -> Dict[str, any]:
    """Brief one-line description.

    Longer description explaining the purpose, behavior,
    and any important details about the function.

    Args:
        param1: Description of param1
        param2: Description of param2. Defaults to 0.

    Returns:
        Dictionary containing result data with keys:
        - 'status': Operation status
        - 'data': Result data

    Raises:
        ValueError: If param1 is empty
        TypeError: If param2 is not an integer

    Example:
        >>> result = complex_function("test", 42)
        >>> print(result['status'])
        'success'

    Note:
        This function is expensive for large datasets.

    See Also:
        simple_function: Simpler alternative
    """
    pass
```

---

## Pull Request Process

### Before Submitting PR
- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] New tests added for new functionality
- [ ] Documentation updated
- [ ] Commits are clean and well-described
- [ ] Branch is up to date with main

### PR Template
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Related Issues
Closes #123

## Testing
Describe testing performed

## Checklist
- [ ] Tests pass
- [ ] Documentation updated
- [ ] Code follows style guide
```

### Review Process
1. **Automated Checks**: CI/CD runs tests
2. **Code Review**: Maintainer reviews code
3. **Feedback**: Address review comments
4. **Approval**: Maintainer approves PR
5. **Merge**: Maintainer merges PR

### After Merge
- Delete your feature branch
- Update your fork
- Celebrate! 🎉

---

## Development Tools

### Recommended IDE Setup
- **VS Code** with extensions:
  - Python
  - Pylance
  - Python Test Explorer
  - GitLens

### Pre-commit Hooks
```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

### Code Quality Tools
```bash
# Format code
black .
isort .

# Lint code
pylint **/*.py
flake8 .

# Type checking
mypy .

# Security scan
bandit -r .
safety check
```

---

## Questions or Need Help?

- **Documentation**: Check [README.md](README.md) and [ARCHITECTURE.md](ARCHITECTURE.md)
- **Issues**: Search [existing issues](https://github.com/panamantis/jan23/issues)
- **Discussions**: Use GitHub Discussions for questions
- **Contact**: Reach out to maintainers

---

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

**Thank you for contributing to Jany23 TruthKit!** 🚀
