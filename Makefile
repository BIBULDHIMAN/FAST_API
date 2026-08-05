.PHONY: venv install run test env

venv:
	python3 -m venv .venv

install: venv
	. .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

run:
	. .venv/bin/activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000

test:
	. .venv/bin/activate && pytest -q

env:
	cp .env.example .env || true
	@echo "Copied .env.example to .env. Edit .env with real values."
