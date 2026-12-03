import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {
    ".git", ".venv", ".deps", ".deps-audit", ".testdeps", ".ruff",
    ".venv-audit", "__pycache__", "data/raw", "data/warehouse",
}
PATTERNS = {
    "private key": re.compile(rb"-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY-----"),
    "GitHub token": re.compile(rb"gh[pousr]_[A-Za-z0-9_]{20,}"),
    "Snowflake password": re.compile(rb"SNOWFLAKE_PASSWORD[ \t]*=[ \t]*[^\s\r\n]+"),
}
findings = []
for path in ROOT.rglob("*"):
    relative = path.relative_to(ROOT).as_posix()
    if not path.is_file() or any(part in relative for part in SKIP):
        continue
    if path.suffix.lower() in {".pdf", ".xlsx", ".png", ".jpg", ".parquet", ".duckdb"}:
        continue
    content = path.read_bytes()
    for label, pattern in PATTERNS.items():
        if pattern.search(content):
            findings.append(f"{relative}: {label}")
if findings:
    print("\n".join(findings))
    sys.exit(1)
print("Privacy scan passed: no configured secret patterns found.")
