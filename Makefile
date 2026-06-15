.PHONY: test lint install

install:
	python3 -m pip install -q pytest

test:
	python3 -m pytest -q

lint:
	python3 -m py_compile src/calc.py tests/test_calc.py
