# Contributing to SSFCF Framework

Thank you for your interest in contributing to the Sequential Spatial Function Composition Framework (SSFCF)! This document provides guidelines for contributing to the project.

## 🎯 Project Philosophy

This project emphasizes:
- **Scientific integrity** and honest assessment
- **Systematic development** over revolutionary claims
- **Practical applications** with real-world impact
- **Interpretability** and explainability
- **Reproducible research** with open science principles

## 🚀 Getting Started

### Development Setup

1. **Fork and clone the repository**
```bash
git clone https://github.com/[your-username]/ssfcf-framework.git
cd ssfcf-framework
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install development dependencies**
```bash
pip install -e ".[dev]"
```

4. **Install pre-commit hooks**
```bash
pre-commit install
```

## 🛠️ Development Guidelines

### Code Style

- **Python**: Follow PEP 8 with Black formatting
- **Line length**: 88 characters (Black default)
- **Type hints**: Use type hints for all public functions
- **Docstrings**: Use Google-style docstrings

### Code Quality

- **Testing**: Write tests for all new functionality
- **Coverage**: Maintain >90% test coverage
- **Linting**: Code must pass flake8 and mypy checks
- **Documentation**: Update documentation for API changes

### Testing

Run the test suite:
```bash
pytest tests/ -v --cov=src/ssfcf
```

Run specific test categories:
```bash
pytest tests/test_core.py -v          # Core functionality
pytest tests/test_components.py -v    # Components
pytest tests/test_applications.py -v  # Applications
```

## 📝 Types of Contributions

### 1. Bug Reports

When reporting bugs, please include:
- **Environment**: Python version, OS, package versions
- **Reproduction steps**: Minimal code to reproduce the issue
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens
- **Error messages**: Full traceback if applicable

### 2. Feature Requests

For new features, please provide:
- **Use case**: Why is this feature needed?
- **Proposed solution**: How should it work?
- **Alternatives**: Other approaches considered
- **Implementation**: Rough implementation plan

### 3. Code Contributions

#### Algorithm Improvements
- **Automatic structure discovery**: Better algorithms for component selection
- **Optimization methods**: Improved parameter optimization
- **Performance**: Faster evaluation and training
- **Numerical stability**: Better handling of edge cases

#### New Applications
- **Domain-specific variants**: Medical, engineering, climate, etc.
- **Integration examples**: With popular ML frameworks
- **Benchmarks**: New test cases and comparisons
- **Tutorials**: Educational materials

#### Documentation
- **API documentation**: Improve function/class documentation
- **Tutorials**: Step-by-step guides for new users
- **Examples**: Real-world application examples
- **Research materials**: Supplementary research content

## 🔬 Research Contributions

### Academic Standards

- **Reproducibility**: All results must be reproducible
- **Honest assessment**: Include limitations and failure cases
- **Proper citations**: Credit existing work appropriately
- **Peer review**: Welcome constructive criticism

### Research Areas

1. **Theoretical Analysis**
   - Approximation bounds and convergence analysis
   - Function class characterization
   - Complexity analysis

2. **Algorithmic Development**
   - Automatic structure discovery
   - Multi-objective optimization
   - Distributed computing approaches

3. **Application Development**
   - New domain applications
   - Comparative studies
   - User experience research

## 📋 Pull Request Process

### Before Submitting

1. **Create an issue** to discuss major changes
2. **Write tests** for new functionality
3. **Update documentation** as needed
4. **Run the full test suite** and ensure it passes
5. **Check code style** with Black and flake8

### Pull Request Guidelines

1. **Clear title**: Descriptive title summarizing the change
2. **Detailed description**: What, why, and how of the change
3. **Link issues**: Reference related issues
4. **Test coverage**: Include tests for new code
5. **Documentation**: Update docs for API changes

### Review Process

1. **Automated checks**: CI must pass
2. **Code review**: At least one maintainer review
3. **Testing**: Verify functionality works as expected
4. **Documentation**: Ensure docs are updated
5. **Merge**: Squash and merge when approved

## 🏗️ Project Structure

### Core Components

```
src/ssfcf/
├── core.py              # Main framework classes
├── components.py        # Function components (sigmoid, linear, etc.)
├── optimization.py      # Parameter optimization algorithms
├── visualization.py     # Plotting and visualization
└── utils/
    ├── signal_analysis.py  # Signal processing utilities
    └── benchmarks.py       # Benchmark functions
```

### Adding New Components

1. **Inherit from base class**: Extend `FunctionComponent`
2. **Implement required methods**: `evaluate`, `get_parameters`, etc.
3. **Add tests**: Comprehensive test coverage
4. **Update documentation**: API docs and examples

### Adding New Applications

1. **Create example script**: In `examples/` directory
2. **Include sample data**: In `data/` directory if needed
3. **Write documentation**: Explain the application
4. **Add tests**: Verify the example works

## 🧪 Testing Guidelines

### Test Categories

1. **Unit tests**: Individual function/class testing
2. **Integration tests**: Component interaction testing
3. **Application tests**: End-to-end application testing
4. **Performance tests**: Benchmark and timing tests

### Test Requirements

- **Comprehensive coverage**: Test normal and edge cases
- **Clear naming**: Descriptive test function names
- **Independent tests**: Tests should not depend on each other
- **Fast execution**: Keep test runtime reasonable

## 📚 Documentation Standards

### Code Documentation

- **Docstrings**: All public functions and classes
- **Type hints**: Use for all function parameters and returns
- **Examples**: Include usage examples in docstrings
- **Parameters**: Document all parameters and return values

### User Documentation

- **Clear explanations**: Assume basic Python knowledge
- **Working examples**: All examples should run
- **Visual aids**: Include plots and diagrams where helpful
- **Troubleshooting**: Common issues and solutions

## 🤝 Community Guidelines

### Code of Conduct

- **Be respectful**: Treat all contributors with respect
- **Be constructive**: Provide helpful feedback
- **Be inclusive**: Welcome contributors of all backgrounds
- **Be patient**: Help newcomers learn the project

### Communication

- **GitHub issues**: For bug reports and feature requests
- **Pull requests**: For code contributions
- **Discussions**: For general questions and ideas
- **Email**: For private matters (see contact info)

## 🏆 Recognition

Contributors will be recognized in:
- **README**: Major contributors listed
- **Research papers**: Significant contributions acknowledged
- **Release notes**: Contributors credited for each release
- **Documentation**: Author attribution where appropriate

## 📞 Getting Help

If you need help:
1. **Check documentation**: README and docs/ directory
2. **Search issues**: Existing issues might have answers
3. **Create an issue**: For specific questions
4. **Contact maintainers**: For urgent matters

## 🎯 Contribution Priorities

### High Priority
- **Bug fixes**: Especially for core functionality
- **Performance improvements**: Optimization and efficiency
- **Documentation**: User guides and API docs
- **Test coverage**: Improving test suite

### Medium Priority
- **New applications**: Domain-specific examples
- **Algorithm improvements**: Better optimization methods
- **Integration**: With popular ML frameworks
- **Tutorials**: Educational materials

### Low Priority
- **Code refactoring**: Unless it improves performance/readability
- **Style changes**: Unless they improve maintainability
- **Feature additions**: Unless they address real user needs

Thank you for contributing to SSFCF! Your contributions help advance interpretable machine learning and benefit the research community.
