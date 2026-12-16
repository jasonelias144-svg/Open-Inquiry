BOOK ?= tests/fixtures/paper-boats.txt
PY ?= python3
.PHONY: build review test
build: ; $(PY) pipeline/build.py $(BOOK) $(ARGS)
review: ; $(PY) pipeline/build.py $(BOOK) --review-only
test: ; $(PY) tests/run.py
