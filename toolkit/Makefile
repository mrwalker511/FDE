.PHONY: install lint format typecheck test check exercises eval mcp docker-build docker-run deploy-dry-run

EVAL_DATASET ?= examples/denials/cases.jsonl
EVAL_TARGET ?= examples/denials/target.py:keyword_classify
EVAL_SCORERS ?= --scorer exact_match
EVAL_THRESHOLD ?= 0.8
IMAGE ?= fdekit:local
# exercises/ is course material; engagement copies leave it out.
LINT_PATHS := src tests examples $(wildcard exercises)

install:
	uv sync --frozen

lint:
	uv run ruff check $(LINT_PATHS)
	uv run ruff format --check $(LINT_PATHS)

format:
	uv run ruff check --fix $(LINT_PATHS)
	uv run ruff format $(LINT_PATHS)

typecheck:
	uv run mypy

test:
	uv run pytest --cov --cov-report=term-missing

check: lint typecheck test

# The reference answers to the course exercises (weeks 2 to 4). Your own answers:
# uv run pytest exercises/<folder>
exercises:
	@if [ -d exercises ]; then uv run pytest exercises --solutions; else echo "No exercises in this copy."; fi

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
