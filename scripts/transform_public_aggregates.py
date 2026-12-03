import json

from src.paths import MANIFESTS
from src.transformations.public_aggregates import transform_all


if __name__ == "__main__":
    result = transform_all()
    (MANIFESTS / "public_aggregate_transform_results.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))
