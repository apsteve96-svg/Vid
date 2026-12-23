"""Best-effort cloud runtime diagnostics; no model downloads or paid API calls."""
from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
from pathlib import Path
from typing import Any


def _run(command: list[str]) -> str | None:
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=5, check=False)
        return result.stdout.strip() if result.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def _memory_gib() -> dict[str, float | None]:
    values: dict[str, int] = {}
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        for line in meminfo.read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[0] in {"MemTotal:", "MemAvailable:"}:
                values[parts[0]] = int(parts[1])
    total = values.get("MemTotal:", 0) / 1024**2
    available = values.get("MemAvailable:", 0) / 1024**2
    return {"total_gib": round(total, 2) if total else None,
            "available_gib": round(available, 2) if available else None}


def _gpu_info() -> dict[str, Any]:
    gpu: dict[str, Any] = {"available": False, "name": None, "vram_total_gib": None,
                           "vram_free_gib": None, "source": None}
    try:
        import torch
        if torch.cuda.is_available():
            props = torch.cuda.get_device_properties(0)
            gpu.update(available=True, name=props.name,
                       vram_total_gib=round(props.total_memory / 1024**3, 2),
                       vram_free_gib=round(torch.cuda.mem_get_info(0)[0] / 1024**3, 2),
                       source="pytorch", cuda_version=torch.version.cuda)
            return gpu
    except (ImportError, RuntimeError, AttributeError):
        pass
    output = _run(["nvidia-smi", "--query-gpu=name,memory.total,memory.free",
                   "--format=csv,noheader,nounits"])
    if output:
        fields = [part.strip() for part in output.splitlines()[0].split(",")]
        if len(fields) >= 3:
            try:
                gpu.update(available=True, name=fields[0],
                           vram_total_gib=round(float(fields[1]) / 1024, 2),
                           vram_free_gib=round(float(fields[2]) / 1024, 2),
                           source="nvidia-smi")
            except ValueError:
                pass
    return gpu


def _recommendations(report: dict[str, Any]) -> list[str]:
    recommendations: list[str] = []
    gpu = report["gpu"]
    if not gpu["available"]:
        recommendations.append("Aucun GPU NVIDIA détecté : ne pas lancer de génération vidéo lourde.")
    elif (gpu.get("vram_free_gib") or 0) < 8:
        recommendations.append("VRAM libre inférieure à 8 Gio : choisir un moteur léger ou réduire la résolution.")
    else:
        recommendations.append("GPU détecté : vérifier les exigences exactes du modèle avant téléchargement.")
    if (report["disk"].get("free_gib") or 0) < 15:
        recommendations.append("Espace disque libre inférieur à 15 Gio : éviter le téléchargement des poids vidéo.")
    if not report["ffmpeg"]["available"]:
        recommendations.append("FFmpeg absent : installer FFmpeg avant le montage et l'export MP4.")
    return recommendations


def diagnose_runtime(work_dir: str | None = None) -> dict[str, Any]:
    root = Path(work_dir or os.getcwd()).resolve()
    usage = shutil.disk_usage(root)
    report = {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "working_directory": str(root),
        "gpu": _gpu_info(),
        "ram": _memory_gib(),
        "disk": {"total_gib": round(usage.total / 1024**3, 2),
                 "free_gib": round(usage.free / 1024**3, 2)},
        "cuda_compiler": bool(_run(["nvcc", "--version"])),
        "ffmpeg": {"available": bool(shutil.which("ffmpeg")),
                   "path": shutil.which("ffmpeg")},
    }
    report["recommendations"] = _recommendations(report)
    return report


def format_report(report: dict[str, Any]) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False)
