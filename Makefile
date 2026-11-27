PY ?= .venv/bin/python
PYTHONPATH := src
ARRANGEMENT := songs/half-moon-run/full-circle/transcription/arrangement.yaml
MIDI_DIR := songs/half-moon-run/full-circle/midi
CHECKSUMS := cd $(MIDI_DIR) && sha256sum *.mid > SHA256SUMS

.PHONY: setup build checksums verify test clean

setup:
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -e '.[dev]'

build:
	PYTHONPATH=$(PYTHONPATH) $(PY) -m webfishing_midi.cli build --arrangement $(ARRANGEMENT) --output $(MIDI_DIR)
	$(CHECKSUMS)

checksums:
	$(CHECKSUMS)

verify:
	PYTHONPATH=$(PYTHONPATH) $(PY) -m webfishing_midi.cli verify --arrangement $(ARRANGEMENT) --output $(MIDI_DIR)

test:
	PYTHONPATH=$(PYTHONPATH) $(PY) -m pytest -q

clean:
	rm -rf .pytest_cache
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
