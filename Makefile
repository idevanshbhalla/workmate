.PHONY: setup db-up db-down test lint format run datagen ingest eval

setup:
	uv sync --locked

db-up:
	docker compose up -d

db-down:
	docker compose down

test:
	uv run pytest -v

lint:
	uv run ruff check .
	uv run mypy workmate

format:
	uv run ruff format .

run:
	uv run uvicorn workmate.api.main:app --reload

datagen ingest eval:
	@echo "Not implemented yet: $@"
	@exit 1