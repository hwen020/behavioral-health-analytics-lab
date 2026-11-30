import json
from pathlib import Path

import httpx

from src.paths import MANIFESTS, ROOT
from src.discovery.registry import load_registry, write_inventory


def check_pages(registry_path: Path = ROOT / "config" / "datasets.yml") -> list[dict]:
    results = []
    for spec in load_registry(registry_path):
        result = {
            "dataset_id": spec.id,
            "official_page": str(spec.official_page),
            "status_code": None,
            "final_url": None,
            "content_type": None,
        }
        try:
            response = httpx.get(
                str(spec.official_page),
                follow_redirects=True,
                timeout=30,
                headers={"User-Agent": "behavioral-health-analytics-lab/0.1 (public research)"},
            )
            result.update(
                status_code=response.status_code,
                final_url=str(response.url),
                content_type=response.headers.get("content-type"),
            )
        except httpx.HTTPError as exc:
            result["error"] = str(exc)
        results.append(result)
    (MANIFESTS / "source_availability.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )
    return results


def main() -> None:
    specs = load_registry(ROOT / "config" / "datasets.yml")
    write_inventory(MANIFESTS / "source_inventory.json", specs)
    results = check_pages()
    failures = sum(item.get("status_code") not in range(200, 400) for item in results)
    if failures:
        print(f"{failures} source page(s) unavailable; detailed evidence is in the manifest")


if __name__ == "__main__":
    main()
