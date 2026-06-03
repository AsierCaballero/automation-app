# Contributing to Automation App

Thank you for considering contributing to Automation App!

## Development Setup

1. Clone the repository
2. Create a virtual environment: `python -m venv venv && source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Initialize the database: `python cli.py web init`

## Code Style

- Follow PEP 8 guidelines
- Use type hints for all function signatures
- Write docstrings for public functions and classes
- Keep functions focused and single-purpose

## Testing

Run tests with pytest:

```bash
pytest tests/ -v
```

Run specific test file:

```bash
pytest tests/test_scheduler.py -v
```

## Commit Messages

Use conventional commits:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `test:` Test additions or changes
- `refactor:` Code refactoring
- `chore:` Maintenance tasks
- `ci:` CI/CD changes

## Pull Request Process

1. Create a feature branch from `main`
2. Add tests for any new functionality
3. Ensure all tests pass
4. Update documentation if needed
5. Submit a pull request with a clear description

## Project Structure

```
automation-app/
├── app/           # Application core
├── cli/           # CLI commands
├── k8s/           # Kubernetes manifests
├── terraform/     # Terraform module
├── tests/         # Test suite
└── docs/          # Documentation
```
