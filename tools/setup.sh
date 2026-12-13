#!/bin/sh
# One-time setup on a new machine: Python venv with Playwright + Chromium, and the PDF pre-commit hook.
set -e
cd "$(git rev-parse --show-toplevel)"
python3 -m venv .venv
.venv/bin/pip install -q playwright
.venv/bin/playwright install chromium
git config core.hooksPath tools/hooks
echo "ready: every commit that touches a deck now rebuilds <deck>/<deck>.pdf"
