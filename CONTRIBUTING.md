# Contributing

Thank you for your interest in contributing to the Healthcare Front-Desk Agent! This document provides guidelines to help you get started.

## Getting Started

1. **Fork** the repository and clone your fork locally.
2. Create a virtual environment and install dependencies:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   # source .venv/bin/activate   # macOS / Linux
   pip install -r requirements.txt
   ```

3. Copy `.env.template` to `.env` and fill in your Azure AI Foundry credentials.
4. Run the agent locally to verify your setup:

   ```bash
   python app.py
   ```

## Making Changes

1. Create a new branch for your work:

   ```bash
   git checkout -b feature/my-change
   ```

2. Make your changes, keeping commits focused and well-described.
3. Test your changes locally by running the agent and verifying the conversation flows.
4. Push your branch and open a Pull Request against `main`.

## Adding a New Skill

Skills live in the `skills/` directory. To add a new skill:

1. Create a new subdirectory under `skills/` (e.g. `skills/my-skill/`).
2. Add a `SKILL.md` file with YAML frontmatter (`name`, `description`, `license`, `metadata`) followed by the skill instructions. See `skills/patient-intake/SKILL.md` as an example.
3. Optionally add `assets/` and `references/` subdirectories for templates, policies, or reference documents.
4. The `SkillsProvider` in `app.py` auto-discovers skills — no code changes needed.

## Code Style

- Follow [PEP 8](https://peps.python.org/pep-0008/) for Python code.
- Use type hints for function signatures.
- Include docstrings for public functions.
- Keep the codebase simple — avoid over-engineering.

## Reporting Issues

Open a GitHub Issue with:

- A clear description of the problem or suggestion.
- Steps to reproduce (if reporting a bug).
- Expected vs. actual behavior.

## Pull Request Guidelines

- Keep PRs focused on a single change.
- Reference any related issues in the PR description.
- Ensure your changes don't break existing functionality.
- Update documentation (README, SKILL.md) if your change affects usage.

## License

By contributing, you agree that your contributions will be licensed under the [Apache License 2.0](LICENSE).
