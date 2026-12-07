PY ?= python3

.PHONY: install lint test

install:
	$(PY) -m pip install -e ".[dev]"

lint:
	$(PY) -m ruff check .
	$(PY) -m mypy .

test:
	$(PY) -m pytest
