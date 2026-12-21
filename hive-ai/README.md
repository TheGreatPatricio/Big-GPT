# Hive Pocket AI — Engine

Standalone Python workspace for developing the Hive Pocket rules engine and an AI training pipeline. The browser game (including `index-v5-smooth.html`) remains untouched.

## Environment setup

Python 3.11+ recommended.

```bash
cd hive-ai
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
```

## Layout

- `engine/`: pure Python state, coordinates, legal actions, transitions, terminal checks — no DOM.
- `ai/`: state encoding, model, baseline bots, self-play, training/evaluation.
- `tests/`: unit tests and future browser/Python parity fixtures.
- `exports/`: model artifacts for later Web Worker integration; generated artifacts ignored by Git.

This is scaffolding, not a complete engine yet. First milestone: canonical state/action representation and tested legal placement/connectivity. Then add piece movement, terminal checks, and parity tests against the browser implementation.
