#!/usr/bin/env python3
"""Makefile generator — common targets by language."""
import sys
T={"python":""".PHONY: install test lint run clean
install:\n\tpip install -r requirements.txt
test:\n\tpython -m pytest
lint:\n\tflake8 . && mypy .
run:\n\tpython main.py
clean:\n\trm -rf __pycache__ *.egg-info dist build .mypy_cache""",
"node":""".PHONY: install test lint build run clean
install:\n\tnpm ci
test:\n\tnpm test
lint:\n\tnpm run lint
build:\n\tnpm run build
run:\n\tnode src/index.js
clean:\n\trm -rf node_modules dist coverage""",
"go":""".PHONY: build test lint run clean
build:\n\tgo build -o bin/ ./...
test:\n\tgo test ./...
lint:\n\tgolangci-lint run
run:\n\tgo run .
clean:\n\trm -rf bin/"""}
def cli():
    if len(sys.argv)<2: print("Usage: makefile_gen python|node|go"); sys.exit(1)
    lang = sys.argv[1].lower()
    if lang in T: print(T[lang])
    else: print(f"Available: {list(T.keys())}")
if __name__=="__main__": cli()
