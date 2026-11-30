import json
from pathlib import Path

from src.discovery.registry import DatasetSpec, load_registry
from src.ingestion.download import DownloadError, append_manifest, download_spec
from src.paths import MANIFESTS, RAW, ROOT


EXTENSIONS = {"csv": ".csv", "html": ".htm", "pdf": ".pdf", "xlsx": ".xlsx"}


def destination_for(spec: DatasetSpec) -> Path:
    return RAW / spec.agency.lower().replace(" ", "_") / f"{spec.id}{EXTENSIONS.get(spec.format, '')}"


def main() -> None:
    specs = load_registry(ROOT / "config" / "datasets.yml")
    for spec in specs:
        if not spec.enabled or spec.artifact_url is None:
            continue
        try:
            entry = download_spec(spec, destination_for(spec))
            entry["status"] = "PASS"
        except DownloadError as exc:
            entry = {"dataset_id": spec.id, "status": "BLOCKED", "error": str(exc)}
        append_manifest(MANIFESTS / "download_manifest.jsonl", entry)
        print(json.dumps(entry, sort_keys=True))


if __name__ == "__main__":
    main()
