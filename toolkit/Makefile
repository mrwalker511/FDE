.PHONY: install lint format typecheck test check eval mcp docker-build docker-run deploy-dry-run

EVAL_DATASET ?= examples/denials/cases.jsonl
EVAL_TARGET ?= examples/denials/target.py:keyword_classify
EVAL_SCORERS ?= --scorer exact_match
EVAL_THRESHOLD ?= 0.8
IMAGE ?= fdekit:local

install:
	uv sync --frozen

lint:
	uv run ruff check src tests examples
	uv run ruff format --check src tests examples

format:
	uv run ruff check --fix src tests examples
	uv run ruff format src tests examples

typecheck:
	uv run mypy

test:
	uv run pytest --cov --cov-report=term-missing

check: lint typecheck test

# The eval gate: exits 1 when the pass rate is below EVAL_THRESHOLD.
eval:
	uv run fdekit eval run --dataset $(EVAL_DATASET) --target $(EVAL_TARGET) \
		$(EVAL_SCORERS) --threshold $(EVAL_THRESHOLD) --name denials --report eval-report.md

mcp:
	uv run fdekit-mcp

docker-build:
	docker build -f deploy/Dockerfile -t $(IMAGE) .

docker-run:
	docker run --rm -p 8000:8000 --env-file .env $(IMAGE)

deploy-dry-run:
	deploy/deploy-cloud-run.sh --dry-run
