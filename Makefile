.PHONY: test install

install:
	python -m pip install -r requirements.txt pytest

test:
	python -m pytest tests -q
