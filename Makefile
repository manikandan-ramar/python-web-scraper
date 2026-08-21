VENV := .venv
PYTHON := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

.PHONY: venv install run clean

venv:
	python3 -m venv $(VENV)

install: venv
	$(PIP) install -r requirements.txt

freeze:
	$(PIP) freeze > requirements.txt

dev:
	uvicorn src.main:app --reload --host 0.0.0.0 --port 3000

start:
	uvicorn src.main:app --host 0.0.0.0 --port 3000

clean:
	rm -rf $(VENV)