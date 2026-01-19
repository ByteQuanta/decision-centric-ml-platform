.PHONY: setup lint

setup:
	conda env create -f environment.yml || true

lint:
	python -m compileall .
