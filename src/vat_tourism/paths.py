"""All folder paths in one place."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "config"
RAW = ROOT / "data" / "raw" / "eurostat"     # archived API responses + MANIFEST.json, never edited by hand
PROCESSED = ROOT / "data" / "processed"      # generated panel
TABLES = ROOT / "output" / "tables"          # result tables
FIGURES = ROOT / "output" / "figures"        # SVG + PNG, captions.md
FIGURE_DATA = FIGURES / "data"               # the numbers behind every figure (CSV)
DOCS = ROOT / "docs"                         # generated list of Eurostat series (Table A1)
REFERENCE = ROOT / "reference"               # key results of the report, compared by checks.py

sys.path.insert(0, str(CONFIG))
import settings  # noqa: E402,F401


def ensure():
    for p in [RAW, PROCESSED, TABLES, FIGURES, FIGURE_DATA, DOCS]:
        p.mkdir(parents=True, exist_ok=True)
