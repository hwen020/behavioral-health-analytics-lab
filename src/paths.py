from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = DATA / "raw"
STAGING = DATA / "staging"
CURATED = DATA / "curated"
WAREHOUSE = DATA / "warehouse"
MANIFESTS = DATA / "manifests"
DELIVERABLES = ROOT / "deliverables"
REPORTS = ROOT / "reports"
