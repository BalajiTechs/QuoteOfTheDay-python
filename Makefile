.PHONY: help install dev test lint format type-check docker-build docker-up docker-down docker-logs clean coverage

help:
	@echo "Quote of the Day - Development Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make install       Install dependencies"
	@echo "  make dev           Install dev dependencies"
	@echo ""
	@echo "Development:"
	@echo "  make run           Run Flask app locally"
	@echo "  make test          Run pytest tests"
	@echo "  make coverage      Run tests with coverage report"
	@echo ""
	@echo "Code Quality:"
	@echo "  make lint          Run all linters (flake8, black, isort, mypy)"
	@echo "  make format        Auto-format code (black, isort)"
	@echo "  make type-check    Run type checking (mypy)"
	@echo "  make check         Run all checks (lint, test, coverage)"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build  Build Docker image"
	@echo "  make docker-up     Start Docker Compose"
	@echo "  make docker-down   Stop Docker Compose"
	@echo "  make docker-logs   View Docker Compose logs"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean         Remove build artifacts and cache"
	@echo "  make venv          Create virtual environment"

# Setup targets
install:
	pip install -r requirements.txt

dev: install
	pip install pytest pytest-cov flake8 black isort mypy

venv:
	python -m venv venv
	. venv/bin/activate && pip install -r requirements.txt

# Running targets
run:
	python app.py

# Testing targets
test:
	pytest tests/ -v

coverage:
	pytest tests/ -v --cov=app --cov-report=html --cov-report=term-missing
	@echo "Coverage report generated: htmlcov/index.html"

# Code quality targets
lint:
	@echo "Running flake8..."
	flake8 app tests --max-line-length=100 --count --statistics
	@echo "Running black check..."
	black --check --diff app tests
	@echo "Running isort check..."
	isort --check-only --diff app tests
	@echo "Running mypy..."
	mypy app --ignore-missing-imports

format:
	@echo "Formatting with black..."
	black app tests
	@echo "Sorting imports with isort..."
	isort app tests

type-check:
	mypy app --ignore-missing-imports --no-implicit-optional

check: lint test coverage

# Docker targets
docker-build:
	docker-compose build

docker-up:
	docker-compose up

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f quote-app

# Utility targets
clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/ dist/ .eggs/
	rm -rf .coverage htmlcov/
	rm -rf .mypy_cache/ .pytest_cache/
	rm -rf .tox/
	@echo "Cleaned up build artifacts"

# CI-like target - run all checks locally before push
pre-commit: format lint test

all: clean install dev check
