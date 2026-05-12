UV ?= uv
DOCKER_COMPOSE ?= docker compose

.PHONY: sync fmt lint typecheck test ci compose-up compose-down compose-smoke

sync:
	$(UV) sync --all-packages --group dev

fmt:
	$(UV) run ruff format .

lint:
	$(UV) run ruff check .

typecheck:
	$(UV) run mypy .

test:
	$(UV) run pytest

ci: lint typecheck test

compose-up:
	$(DOCKER_COMPOSE) up -d postgres redis otel-collector prometheus grafana

compose-down:
	$(DOCKER_COMPOSE) down --remove-orphans

compose-smoke:
	$(DOCKER_COMPOSE) config
