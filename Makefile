PYTHON ?= $(shell for p in python3 python3.14 python3.13 python3.12 python3.11; do \
	$$p -c "import tomllib" 2>/dev/null && { echo $$p; exit; }; done; echo python3)
export OUT

.PHONY: verify verify-release package

verify:
	$(PYTHON) -B -m unittest -v
	$(PYTHON) reference.py

verify-release: verify
	$(PYTHON) reference.py --release

package: verify
	$(PYTHON) reference.py --package "$$OUT"
