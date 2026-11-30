import hashlib
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

from src.discovery.registry import DatasetSpec


class DownloadError(RuntimeError):
    pass


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def download_spec(
    spec: DatasetSpec,
    destination: Path,
    max_attempts: int = 4,
    sleep: callable = time.sleep,
) -> dict:
    if spec.artifact_url is None:
        raise DownloadError(f"{spec.id} has no downloadable artifact URL")
    temporary = destination.with_suffix(destination.suffix + ".part")
    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            with httpx.Client(
                follow_redirects=True,
                timeout=httpx.Timeout(60, connect=15),
                headers={"User-Agent": "behavioral-health-analytics-lab/0.1 (public research)"},
            ) as client:
                with client.stream("GET", str(spec.artifact_url)) as response:
                    response.raise_for_status()
                    expected = (
                        response.headers.get("content-length")
                        if not response.headers.get("content-encoding")
                        else None
                    )
                    written = 0
                    with temporary.open("wb") as handle:
                        for chunk in response.iter_bytes(1024 * 1024):
                            handle.write(chunk)
                            written += len(chunk)
                    if expected and written != int(expected):
                        raise DownloadError(f"incomplete download: {written}/{expected} bytes")
            temporary.replace(destination)
            return {
                "dataset_id": spec.id,
                "artifact_url": str(spec.artifact_url),
                "downloaded_at": datetime.now(timezone.utc).isoformat(),
                "path": str(destination.relative_to(destination.parents[2])),
                "bytes": destination.stat().st_size,
                "sha256": sha256(destination),
                "attempts": attempt,
            }
        except (httpx.HTTPError, OSError, DownloadError) as exc:
            last_error = exc
            temporary.unlink(missing_ok=True)
            if attempt < max_attempts:
                sleep(min(8.0, 0.5 * (2 ** (attempt - 1)) + random.random() * 0.2))
    raise DownloadError(f"Failed to download {spec.id} after {max_attempts} attempts: {last_error}")


def append_manifest(manifest: Path, entry: dict) -> None:
    manifest.parent.mkdir(parents=True, exist_ok=True)
    with manifest.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, sort_keys=True) + "\n")
