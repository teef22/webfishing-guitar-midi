PY ?= .venv/bin/python
PYTHONPATH := src
ARRANGEMENTS := $(wildcard songs/*/*/transcription/arrangement.yaml)

.PHONY: setup build checksums verify test clean

setup:
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -e '.[dev]'

build:
	@for a in $(ARRANGEMENTS); do \
		dir=$$(dirname $$a); out=$$(dirname $$dir)/midi; \
		echo "building $$a"; \
		PYTHONPATH=$(PYTHONPATH) $(PY) -m webfishing_midi.cli build --arrangement $$a --output $$out || exit 1; \
	done
	$(MAKE) checksums

checksums:
	@for a in $(ARRANGEMENTS); do \
		dir=$$(dirname $$a); out=$$(dirname $$dir)/midi; \
		(cd $$out && sha256sum *.mid > SHA256SUMS) || exit 1; \
	done

verify:
	@for a in $(ARRANGEMENTS); do \
		dir=$$(dirname $$a); out=$$(dirname $$dir)/midi; \
		PYTHONPATH=$(PYTHONPATH) $(PY) -m webfishing_midi.cli verify --arrangement $$a --output $$out || exit 1; \
	done

test:
	PYTHONPATH=$(PYTHONPATH) $(PY) -m pytest -q

clean:
	rm -rf .pytest_cache
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
