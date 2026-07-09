# =============================================================================
# AI Engineering Artifacts — Makefile
# =============================================================================
# Common commands for development, testing, evaluation, and deployment.
#
# Usage:
#   make help          — Show all available commands
#   make up            — Start local development stack
#   make test          — Run all tests
#   make eval          — Run evaluation harness
#   make deploy        — Deploy to staging
# =============================================================================

.PHONY: help up down build test lint eval redteam security deploy clean logs

SHELL := /bin/bash
.DEFAULT_GOAL := help

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
COMPOSE_FILE := 04-production-skeleton/docker-compose.yml
APP_DIR := 04-production-skeleton
PYTHON := python3
PIP := pip3

# ---------------------------------------------------------------------------
# Help
# ---------------------------------------------------------------------------
help: ## Show this help message
	@echo ""
	@echo "AI Engineering Artifacts — Available Commands"
	@echo "=============================================="
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'
	@echo ""

# ---------------------------------------------------------------------------
# Development Stack
# ---------------------------------------------------------------------------
up: ## Start local development stack (app + pgvector + redis + otel + prometheus + grafana)
	@echo "Starting development stack..."
	docker compose -f $(COMPOSE_FILE) up -d
	@echo ""
	@echo "Services:"
	@echo "  App:        http://localhost:8000"
	@echo "  Health:     http://localhost:8000/health"
	@echo "  Docs:       http://localhost:8000/docs"
	@echo "  Prometheus: http://localhost:9090"
	@echo "  Grafana:    http://localhost:3000 (admin/admin)"
	@echo ""

down: ## Stop all services
	docker compose -f $(COMPOSE_FILE) down

restart: ## Restart all services
	docker compose -f $(COMPOSE_FILE) restart

build: ## Build the application Docker image
	docker compose -f $(COMPOSE_FILE) build --no-cache

logs: ## Follow application logs
	docker compose -f $(COMPOSE_FILE) logs -f app

logs-all: ## Follow all service logs
	docker compose -f $(COMPOSE_FILE) logs -f

status: ## Show service status
	docker compose -f $(COMPOSE_FILE) ps

# ---------------------------------------------------------------------------
# Testing
# ---------------------------------------------------------------------------
test: ## Run all tests (unit + integration)
	@echo "Running test suite..."
	cd $(APP_DIR) && $(PYTHON) -m pytest tests/ -v --tb=short --junitxml=test_results.xml
	@echo "Tests complete."

test-unit: ## Run unit tests only
	cd $(APP_DIR) && $(PYTHON) -m pytest tests/unit/ -v --tb=short

test-integration: ## Run integration tests only
	cd $(APP_DIR) && $(PYTHON) -m pytest tests/integration/ -v --tb=short

lint: ## Run linters (ruff + mypy)
	@echo "Running linters..."
	cd $(APP_DIR) && ruff check . && ruff format --check .
	@echo "Linting complete."

format: ## Auto-format code
	cd $(APP_DIR) && ruff format . && ruff check --fix .

# ---------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------
eval: ## Run golden set evaluation harness
	@echo "Running evaluation harness..."
	$(PYTHON) scripts/evaluate.py \
		--dataset 05-golden-dataset/golden_sets/ \
		--threshold 0.95 \
		--output eval_results/
	@echo "Evaluation complete. Results in eval_results/"

eval-quick: ## Run evaluation on subset (50 examples)
	$(PYTHON) scripts/evaluate.py \
		--dataset 05-golden-dataset/golden_sets/ \
		--limit 50 \
		--threshold 0.95

redteam: ## Run red-team adversarial test suite
	@echo "Running red-team suite..."
	$(PYTHON) scripts/redteam_runner.py \
		--prompts 02-red-team-prompts/ \
		--output eval_results/redteam_results.json
	@echo "Red-team complete."

# ---------------------------------------------------------------------------
# Security
# ---------------------------------------------------------------------------
security: ## Run security checks (dependencies + secrets scan)
	@echo "Running security checks..."
	$(PIP) install pip-audit 2>/dev/null
	cd $(APP_DIR) && pip-audit -r requirements.txt
	@echo "Dependency audit complete."

scan-secrets: ## Scan for leaked secrets
	@echo "Scanning for secrets..."
	@if command -v gitleaks &>/dev/null; then \
		gitleaks detect --source . --verbose; \
	else \
		echo "gitleaks not installed. Install: https://github.com/gitleaks/gitleaks"; \
	fi

# ---------------------------------------------------------------------------
# Observability
# ---------------------------------------------------------------------------
dashboards-import: ## Import Grafana dashboards
	@echo "Importing Grafana dashboards..."
	@for f in config/grafana/*.json; do \
		echo "Importing $$f..."; \
		curl -s -X POST http://localhost:3000/api/dashboards/db \
			-H "Content-Type: application/json" \
			-u admin:admin \
			-d @"$$f"; \
	done

# ---------------------------------------------------------------------------
# Deployment
# ---------------------------------------------------------------------------
deploy-staging: ## Deploy to staging environment
	@echo "Deploying to staging..."
	# TODO: Replace with your actual deployment command
	# kubectl apply -f k8s/ --namespace=staging
	# docker compose -f docker-compose.staging.yml up -d
	@echo "Staging deployment complete."

deploy-production: ## Deploy to production (requires confirmation)
	@echo "⚠️  Production deployment"
	@read -p "Are you sure? (yes/no): " confirm && [ "$$confirm" = "yes" ] || exit 1
	# TODO: Replace with your actual production deployment
	@echo "Production deployment complete."

rollback: ## Rollback to previous version
	@echo "Rolling back..."
	# TODO: Replace with your actual rollback command
	@echo "Rollback complete."

# ---------------------------------------------------------------------------
# Database
# ---------------------------------------------------------------------------
db-init: ## Initialize database schema
	@echo "Initializing database..."
	docker compose -f $(COMPOSE_FILE) exec pgvector psql -U postgres -d vectors -f /docker-entrypoint-initdb.d/init.sql
	@echo "Database initialized."

db-shell: ## Open database shell
	docker compose -f $(COMPOSE_FILE) exec pgvector psql -U postgres -d vectors

# ---------------------------------------------------------------------------
# Cleanup
# ---------------------------------------------------------------------------
clean: ## Remove build artifacts and caches
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	rm -rf eval_results/ test_results/ *.eval.json
	@echo "Cleaned."

clean-all: clean down ## Remove everything (containers + volumes + artifacts)
	docker compose -f $(COMPOSE_FILE) down -v --remove-orphans
	@echo "Full cleanup complete."
