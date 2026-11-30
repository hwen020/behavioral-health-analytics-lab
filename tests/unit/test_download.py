from pathlib import Path

import httpx
import pytest

from src.discovery.registry import DatasetSpec
from src.ingestion.download import DownloadError, download_spec, sha256


def spec(url: str) -> DatasetSpec:
    return DatasetSpec(
        id="test_dataset",
        agency="Test",
        dataset="Fixture",
        kind="fixture",
        official_page="https://example.gov/data",
        artifact_url=url,
        format="csv",
        observations="test",
        access="public",
    )


def test_download_checksum(tmp_path: Path, monkeypatch):
    class Client:
        def __init__(self, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return False
        def stream(self, *args, **kwargs):
            class Response:
                headers = {"content-length": "3"}
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    return False
                def raise_for_status(self):
                    pass
                def iter_bytes(self, size):
                    yield b"abc"
            return Response()
    monkeypatch.setattr(httpx, "Client", Client)
    destination = tmp_path / "fixture.csv"
    manifest = download_spec(spec("https://example.gov/fixture.csv"), destination)
    assert manifest["bytes"] == 3
    assert manifest["sha256"] == sha256(destination)


def test_download_failure_does_not_publish_partial_file(tmp_path: Path, monkeypatch):
    class Client:
        def __init__(self, **kwargs):
            pass
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return False
        def stream(self, *args, **kwargs):
            raise httpx.ConnectError("offline")
    monkeypatch.setattr(httpx, "Client", Client)
    destination = tmp_path / "fixture.csv"
    with pytest.raises(DownloadError):
        download_spec(spec("https://example.gov/fixture.csv"), destination,
                      max_attempts=2, sleep=lambda _: None)
    assert not destination.exists()
    assert not destination.with_suffix(".csv.part").exists()
