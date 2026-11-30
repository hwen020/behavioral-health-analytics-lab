import json

from src.paths import MANIFESTS
from src.transformations.cms_ipfqr import transform


if __name__ == "__main__":
    result = transform()
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    (MANIFESTS / "cms_transform_results.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))
