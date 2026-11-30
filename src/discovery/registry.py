import json
from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field, HttpUrl, ValidationError


class DatasetSpec(BaseModel):
    id: str = Field(pattern=r"^[a-z0-9][a-z0-9_-]*$")
    agency: str
    dataset: str
    kind: str
    official_page: HttpUrl
    artifact_url: HttpUrl | None = None
    format: str
    observations: str
    access: str
    enabled: bool = True
    expected_columns: list[str] = Field(default_factory=list)
    notes: str = ""


def load_registry(path: Path) -> list[DatasetSpec]:
    payload: dict[str, Any] = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(payload.get("datasets"), list):
        raise ValueError("registry must contain a datasets list")
    return [DatasetSpec.model_validate(item) for item in payload["datasets"]]


def validate_registry(path: Path) -> list[dict[str, Any]]:
    try:
        return [item.model_dump(mode="json") for item in load_registry(path)]
    except ValidationError as exc:
        raise ValueError(f"Invalid dataset registry: {exc}") from exc


def write_inventory(path: Path, datasets: list[DatasetSpec]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps([item.model_dump(mode="json") for item in datasets], indent=2),
        encoding="utf-8",
    )
