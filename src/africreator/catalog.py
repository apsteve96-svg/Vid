"""Read the declarative model catalogue."""

from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
CATALOG_PATH = ROOT / "config" / "models.yaml"


def load_catalog(path: Path = CATALOG_PATH) -> dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"Model catalogue not found: {path}")
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle) or {}
    if not isinstance(data.get("models", []), list):
        raise ValueError("config/models.yaml: 'models' must be a list")
    return data


def get_model(model_id: str, path: Path = CATALOG_PATH) -> dict[str, Any]:
    for model in load_catalog(path).get("models", []):
        if model.get("id") == model_id:
            return model
    raise KeyError(f"Unknown model id: {model_id}")
