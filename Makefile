.PHONY: help install install-dev clean test test-cov lint format typecheck security infra-up infra-down dev migrate seed

# Default target
.DEFAULT_GOAL := help

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
RED := \033[0;31m
NC := \033[0m # No Color

help: ## Show this help message
	@echo "$(BLUE)MedChain AI - Development Commands$(NC)"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "$(GREEN)%-20s$(NC) %s\n", $$1, $$2}'

# Installation
install: ## Install production dependencies
	@echo "$(BLUE)Installing production dependencies...$(NC)"
	pip install -e .

install-dev: ## Install development dependencies
	@echo "$(BLUE)Installing development dependencies...$(NC)"
	pip install -e ".[dev]"
	pre-commit install
	@echo "$(GREEN)✓ Development environment ready$(NC)"

# Ollama Setup
ollama-setup: ## Pull required Ollama models
	@echo "$(BLUE)Pulling Ollama models...$(NC)"
	ollama pull llama3.1:8b
	ollama pull mistral:7b
	ollama pull qwen2.5-coder:7b
	@echo "$(GREEN)✓ Ollama models ready$(NC)"

# Infrastructure
infra-up: ## Start infrastructure services (DB, Redis, etc.)
	@echo "$(BLUE)Starting infrastructure services...$(NC)"
	docker-compose up -d postgres redis chromadb ollama solana-validator prometheus grafana
	@echo "$(GREEN)✓ Infrastructure services started$(NC)"
	@echo "$(YELLOW)PostgreSQL: localhost:5432$(NC)"
	@echo "$(YELLOW)Redis: localhost:6379$(NC)"
	@echo "$(YELLOW)ChromaDB: localhost:8001$(NC)"
	@echo "$(YELLOW)Ollama: localhost:11434$(NC)"
	@echo "$(YELLOW)Solana: localhost:8899$(NC)"
	@echo "$(YELLOW)Prometheus: localhost:9090$(NC)"
	@echo "$(YELLOW)Grafana: localhost:3000$(NC)"

infra-down: ## Stop infrastructure services
	@echo "$(BLUE)Stopping infrastructure services...$(NC)"
	docker-compose down
	@echo "$(GREEN)✓ Infrastructure services stopped$(NC)"

infra-clean: ## Remove all volumes and data
	@echo "$(RED)Warning: This will delete all data!$(NC)"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker-compose down -v; \
		echo "$(GREEN)✓ All data cleaned$(NC)"; \
	fi

# Development
dev: ## Start all services in development mode
	@echo "$(BLUE)Starting all services...$(NC)"
	docker-compose up --build

dev-detach: ## Start all services in background
	@echo "$(BLUE)Starting all services in background...$(NC)"
	docker-compose up -d --build
	@echo "$(GREEN)✓ All services started$(NC)"

logs: ## Show logs from all services
	docker-compose logs -f

logs-service: ## Show logs from specific service (usage: make logs-service SERVICE=api-gateway)
	@if [ -z "$(SERVICE)" ]; then \
		echo "$(RED)Error: Please specify SERVICE (e.g., make logs-service SERVICE=api-gateway)$(NC)"; \
		exit 1; \
	fi
	docker-compose logs -f $(SERVICE)

# Database
migrate: ## Run database migrations
	@echo "$(BLUE)Running database migrations...$(NC)"
	alembic upgrade head
	@echo "$(GREEN)✓ Migrations completed$(NC)"

migrate-create: ## Create a new migration (usage: make migrate-create MSG="description")
	@if [ -z "$(MSG)" ]; then \
		echo "$(RED)Error: Please specify MSG (e.g., make migrate-create MSG='add users table')$(NC)"; \
		exit 1; \
	fi
	alembic revision --autogenerate -m "$(MSG)"

migrate-rollback: ## Rollback last migration
	@echo "$(BLUE)Rolling back migration...$(NC)"
	alembic downgrade -1

seed: ## Seed database with test data
	@echo "$(BLUE)Seeding database...$(NC)"
	python scripts/seed_database.py
	@echo "$(GREEN)✓ Database seeded$(NC)"

# Testing
test: ## Run all tests
	@echo "$(BLUE)Running tests...$(NC)"
	pytest -v

test-unit: ## Run unit tests only
	@echo "$(BLUE)Running unit tests...$(NC)"
	pytest -v -m unit

test-integration: ## Run integration tests only
	@echo "$(BLUE)Running integration tests...$(NC)"
	pytest -v -m integration

test-e2e: ## Run end-to-end tests
	@echo "$(BLUE)Running e2e tests...$(NC)"
	pytest -v -m e2e

test-cov: ## Run tests with coverage report
	@echo "$(BLUE)Running tests with coverage...$(NC)"
	pytest --cov --cov-report=html --cov-report=term
	@echo "$(GREEN)✓ Coverage report generated at htmlcov/index.html$(NC)"

test-service: ## Run tests for specific service (usage: make test-service SERVICE=diagnosis-service)
	@if [ -z "$(SERVICE)" ]; then \
		echo "$(RED)Error: Please specify SERVICE$(NC)"; \
		exit 1; \
	fi
	pytest services/$(SERVICE)/tests -v

test-watch: ## Run tests in watch mode
	@echo "$(BLUE)Running tests in watch mode...$(NC)"
	pytest-watch

# Code Quality
format: ## Format code with Black
	@echo "$(BLUE)Formatting code...$(NC)"
	black services shared tests scripts
	@echo "$(GREEN)✓ Code formatted$(NC)"

lint: ## Run linting with Ruff
	@echo "$(BLUE)Running linter...$(NC)"
	ruff check services shared tests scripts
	@echo "$(GREEN)✓ Linting completed$(NC)"

lint-fix: ## Fix auto-fixable linting issues
	@echo "$(BLUE)Fixing linting issues...$(NC)"
	ruff check --fix services shared tests scripts

typecheck: ## Run type checking with MyPy
	@echo "$(BLUE)Running type checker...$(NC)"
	mypy services shared
	@echo "$(GREEN)✓ Type checking completed$(NC)"

security: ## Run security checks with Bandit
	@echo "$(BLUE)Running security checks...$(NC)"
	bandit -r services shared -ll
	safety check
	@echo "$(GREEN)✓ Security checks completed$(NC)"

pre-commit: ## Run all pre-commit hooks
	@echo "$(BLUE)Running pre-commit hooks...$(NC)"
	pre-commit run --all-files

quality: format lint typecheck security ## Run all code quality checks

# Docker
docker-build: ## Build all Docker images
	@echo "$(BLUE)Building Docker images...$(NC)"
	docker-compose build

docker-rebuild: ## Rebuild Docker images without cache
	@echo "$(BLUE)Rebuilding Docker images...$(NC)"
	docker-compose build --no-cache

# Blockchain
solana-airdrop: ## Request SOL airdrop for testing (usage: make solana-airdrop WALLET=<address>)
	@if [ -z "$(WALLET)" ]; then \
		echo "$(RED)Error: Please specify WALLET address$(NC)"; \
		exit 1; \
	fi
	solana airdrop 10 $(WALLET) --url http://localhost:8899

solana-balance: ## Check SOL balance (usage: make solana-balance WALLET=<address>)
	@if [ -z "$(WALLET)" ]; then \
		echo "$(RED)Error: Please specify WALLET address$(NC)"; \
		exit 1; \
	fi
	solana balance $(WALLET) --url http://localhost:8899

# Documentation
docs-serve: ## Serve documentation locally
	@echo "$(BLUE)Serving documentation...$(NC)"
	mkdocs serve

docs-build: ## Build documentation
	@echo "$(BLUE)Building documentation...$(NC)"
	mkdocs build

# Cleanup
clean: ## Clean temporary files
	@echo "$(BLUE)Cleaning temporary files...$(NC)"
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.coverage" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".ruff_cache" -exec rm -rf {} +
	rm -rf htmlcov coverage.xml .coverage
	@echo "$(GREEN)✓ Cleanup completed$(NC)"

clean-all: clean infra-clean ## Clean everything including Docker volumes

# CI/CD
ci: format lint typecheck test ## Run full CI pipeline locally

# Quick start
quickstart: install-dev infra-up ollama-setup migrate seed ## Quick start for new developers
	@echo "$(GREEN)=========================================$(NC)"
	@echo "$(GREEN)✓ MedChain AI is ready for development!$(NC)"
	@echo "$(GREEN)=========================================$(NC)"
	@echo ""
	@echo "$(YELLOW)Next steps:$(NC)"
	@echo "  1. Copy .env.example to .env and configure"
	@echo "  2. Run 'make dev' to start all services"
	@echo "  3. Visit http://localhost:8000/docs for API docs"
	@echo ""
