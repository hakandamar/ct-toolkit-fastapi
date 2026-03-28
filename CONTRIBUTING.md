# Contributing

Thank you for your interest in contributing.

## Development Setup

1. Install dependencies:

```bash
uv sync
```

2. Run tests:

```bash
uv run pytest tests/ --cov=. -v -s
```

3. Run the app locally:

```bash
uv run fastapi dev main.py
```

## Pull Request Guidelines

- Keep changes focused and small.
- Add or update tests for functional changes.
- Update README and CHANGELOG for user-facing changes.
- Ensure all tests pass before opening a PR.

## Commit Message Guidance

Use clear, action-oriented commit messages, for example:
- `fix: stabilize l3 test runner behavior`
- `docs: add test result interpretation section`
