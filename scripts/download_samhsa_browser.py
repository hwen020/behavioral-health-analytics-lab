import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

from src.discovery.registry import load_registry
from src.paths import MANIFESTS, RAW, ROOT


def checksum(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    output_dir = RAW / "samhsa"
    output_dir.mkdir(parents=True, exist_ok=True)
    specs = [
        spec for spec in load_registry(ROOT / "config" / "datasets.yml")
        if spec.enabled and spec.agency == "SAMHSA" and spec.artifact_url
    ]
    entries = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True,
            executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        )
        context = browser.new_context(
            accept_downloads=True,
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36"
            ),
        )
        page = context.new_page()
        for spec in specs:
            extension = Path(str(spec.artifact_url)).suffix or ".bin"
            destination = output_dir / f"{spec.id}{extension}"
            try:
                page.goto(str(spec.official_page), wait_until="domcontentloaded", timeout=120000)
                response = page.goto(str(spec.artifact_url), wait_until="commit", timeout=120000)
                if response is None or not response.ok:
                    raise RuntimeError(
                        f"Official artifact returned HTTP {response.status if response else 'none'}"
                    )
                body = response.body()
                expected_magic = b"%PDF" if spec.format == "pdf" else b"<!DOCTYPE html"
                if b"AwsWafIntegration" in body or (
                    spec.format == "pdf" and not body.startswith(expected_magic)
                ):
                    raise RuntimeError("Official site returned an AWS WAF challenge, not the artifact")
                destination.write_bytes(body)
                entry = {
                    "dataset_id": spec.id,
                    "status": "PASS",
                    "method": "Playwright Chromium official-link download",
                    "artifact_url": str(spec.artifact_url),
                    "bytes": destination.stat().st_size,
                    "sha256": checksum(destination),
                    "downloaded_at": datetime.now(timezone.utc).isoformat(),
                }
            except Exception as exc:
                destination.unlink(missing_ok=True)
                entry = {
                    "dataset_id": spec.id,
                    "status": "BLOCKED",
                    "method": "Playwright Chromium official-link download",
                    "error": f"{type(exc).__name__}: {exc}",
                }
            entries.append(entry)
            print(json.dumps(entry, sort_keys=True))
        browser.close()
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    with (MANIFESTS / "samhsa_browser_downloads.jsonl").open("a", encoding="utf-8") as handle:
        for entry in entries:
            handle.write(json.dumps(entry, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
