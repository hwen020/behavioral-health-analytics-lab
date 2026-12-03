import json

from src.validation.reconciliation import reconcile


if __name__ == "__main__":
    result = reconcile()
    print(json.dumps(result, indent=2))
    if result["failed"]:
        raise SystemExit(1)
