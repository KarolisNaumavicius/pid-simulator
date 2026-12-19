# make test | make clean
.PHONY: test clean
test:
	PYTHONPATH=src python3 -m unittest discover -s tests -v
clean:
	rm -rf src/__pycache__ tests/__pycache__
