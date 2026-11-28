#!/usr/bin/env bash
set -e
PROJECT_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$PROJECT_ROOT"
if [ ! -x ".venv/bin/python" ]; then
    echo "Virtual environment not found. Follow the setup steps in README.md first."
    exit 1
fi
exec .venv/bin/python run.py
