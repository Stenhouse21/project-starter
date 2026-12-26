.PHONY: test run clean

test:
	python3 -m unittest discover -s tests -v

run:
	python3 hello.py

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
