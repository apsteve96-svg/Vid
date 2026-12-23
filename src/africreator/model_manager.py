"""On-demand Hugging Face model downloads with reusable cache."""

from pathlib import Path
from typing import Any

from huggingface_hub import snapshot_download

from africreator.catalog import get_model


def download_model(
    model_id: str,
    cache_dir: str | Path | None = None,
    token: str | None = None,
) -> str:
    """Download or reuse a catalogue model and return its local snapshot path.

    The Hugging Face Hub cache reuses existing files. Set HF_HOME or pass
    cache_dir to place the cache on persistent runtime storage.
    """
    model: dict[str, Any] = get_model(model_id)
    if model.get("source") != "huggingface":
        raise NotImplementedError(
            f"Model source '{model.get('source')}' is not supported by this downloader."
        )

    repo_id = model.get("repo_id")
    if not repo_id:
        raise ValueError(f"Model '{model_id}' has no repo_id")

    kwargs: dict[str, Any] = {
        "repo_id": repo_id,
        "revision": model.get("revision") or "main",
        "token": token,
    }
    if cache_dir:
        kwargs["cache_dir"] = str(Path(cache_dir).expanduser())

    return snapshot_download(**kwargs)
