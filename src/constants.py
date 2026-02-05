from pathlib import Path

# Project names and paths
PROJECT_NAME = "backend"
PROJECT_ROOT = Path(PROJECT_NAME)
APPS_DIR = PROJECT_ROOT / "apps"

# Templates location (relative to this file: src/constants.py)
TEMPLATES_DIR = Path(__file__).parent.parent / "templates"
