# Contribution Guide

## Setting up Development Environment

1. Clone the repository
2. Create a virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and configure
5. Run migrations: `python manage.py migrate`
6. Create superuser: `python manage.py createsuperuser`
7. Start server: `python manage.py runserver`

## Code Style

- Follow PEP 8
- Use meaningful variable names
- Add docstrings to functions and classes
- Write tests for new features

## Before Committing

1. Run tests: `pytest`
2. Check code coverage
3. Format code if needed
4. Update documentation

## Creating a PR

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes
3. Commit with clear messages
4. Push and create a pull request
5. Wait for review

Thank you for contributing!
