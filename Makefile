# xhs-agent: generate 1 xiaohongshu quant note from N drafts
# Usage: make run [N=3]
#   N = number of draft notes to generate (default 3); pipeline still returns 1 selected note

PYTHON ?= python3

run:
	$(PYTHON) run.py --num-notes $(or $(N),3)

run-json:
	$(PYTHON) run.py --num-notes $(or $(N),3) --json

.PHONY: run run-json
