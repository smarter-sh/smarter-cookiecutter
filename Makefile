# Shortcuts for working on the template. Run `make` to list them.
PYTHON ?= python3
VENV := venv
BUILD := build

.PHONY: help init lint test bake lint-generated clean

help:
	@echo "make init            a Python virtual environment in $(VENV)/, with cookiecutter and pre-commit, and the git hook"
	@echo "make lint            the template repository's own pre-commit hooks"
	@echo "make test            the template's tests: generate repositories with different answers, and check them"
	@echo "make bake            generate a repository with the default answers into $(BUILD)/, to look at"
	@echo "make lint-generated  generate a repository, and run its own pre-commit hooks, as its Checks workflow will"
	@echo "make clean           remove $(VENV)/ and $(BUILD)/"

init:
	$(PYTHON) -m venv $(VENV)
	$(VENV)/bin/pip install --quiet --upgrade pip
	$(VENV)/bin/pip install --quiet -r requirements/local.txt
	$(VENV)/bin/pre-commit install

lint:
	$(VENV)/bin/pre-commit run --all-files

test:
	$(VENV)/bin/python -m unittest discover -s tests -t . -v

bake:
	$(VENV)/bin/cookiecutter --no-input --overwrite-if-exists --output-dir $(BUILD) .

# The generated repository is a git repository of its own, with every file staged, as after its first commit, so that
# pre-commit sees exactly what a new project's Checks workflow will.
lint-generated:
	$(VENV)/bin/cookiecutter --no-input --overwrite-if-exists --output-dir $(BUILD)/lint .
	cd $(BUILD)/lint/acme-support && { [ -d .git ] || git init -q -b main; } && git add -A && \
		../../../$(VENV)/bin/pre-commit run --all-files --show-diff-on-failure

clean:
	rm -rf $(VENV) $(BUILD)
