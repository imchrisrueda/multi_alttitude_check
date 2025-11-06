# Contributing to Multi Altitude Check

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

Be respectful, inclusive, and constructive in all interactions.

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. Create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Your environment (OS, Python version)
   - Relevant logs or screenshots

### Suggesting Features

1. Check if the feature has been suggested
2. Create an issue describing:
   - The problem it solves
   - Proposed solution
   - Alternative solutions considered

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/YourFeature`
3. Make your changes
4. Write/update tests
5. Update documentation
6. Run tests: `pytest tests/`
7. Run linters: `flake8 src/ tests/`
8. Commit with clear messages
9. Push to your fork
10. Open a Pull Request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/multi_alttitude_check.git
cd multi_alttitude_check

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dev dependencies
pip install -r requirements.txt
pip install -e .

# Run tests
pytest tests/ -v
```

## Code Style

- Follow PEP 8
- Use type hints
- Write docstrings for all public functions/classes
- Keep functions focused and small
- Add comments for complex logic

## Testing

- Write unit tests for new features
- Maintain test coverage above 80%
- Use mocks for external dependencies (ExifTool)

## Documentation

- Update README.md for user-facing changes
- Update API reference for new functions/classes
- Add usage examples when appropriate
- Update CHANGELOG.md

## Commit Messages

Use clear, descriptive commit messages:

```
Add feature for batch processing multiple directories

- Implement batch_process_datasets() function
- Add progress reporting
- Update documentation
```

## Questions?

Open an issue or reach out to the maintainers.

Thank you for contributing! 🎉
