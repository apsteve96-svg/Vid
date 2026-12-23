"""Dynamic registry for interchangeable engine adapters."""

from importlib import import_module
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]
ENGINE_CONFIG = ROOT / "config" / "engines.yaml"


def load_engine_config(path: Path = ENGINE_CONFIG) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def available_engines(path: Path = ENGINE_CONFIG) -> list[dict[str, Any]]:
    return [
        {"id": engine_id, **settings}
        for engine_id, settings in load_engine_config(path).get("engines", {}).items()
    ]


def load_engine(engine_id: str, path: Path = ENGINE_CONFIG) -> Any:
    config = load_engine_config(path).get("engines", {}).get(engine_id)
    if config is None:
        raise KeyError(f"Unknown engine: {engine_id}")
    if not config.get("enabled", False):
        raise RuntimeError(config.get("reason", f"Engine '{engine_id}' is disabled"))
    module = import_module(config["module"])
    engine_class = getattr(module, config["class"])
    return engine_class()
