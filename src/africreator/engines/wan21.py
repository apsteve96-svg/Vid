"""Wan 2.1 text-to-video adapter.

The model is loaded lazily. Tested profile: Diffusers 0.43.0, FP16,
Accelerate balanced device map, Colab Tesla T4.
"""
from __future__ import annotations

import math
import os
from pathlib import Path
from typing import Any

from africreator.engines.base import GenerationRequest, GenerationResult, VideoEngine


class Wan21Engine(VideoEngine):
    engine_id = "wan21"

    def __init__(
        self,
        repo_id: str = "Wan-AI/Wan2.1-T2V-1.3B-Diffusers",
        cache_dir: str | Path | None = None,
        offload_dir: str | Path = "/content/wan_offload",
        gpu_memory: str = "12GB",
        cpu_memory: str = "9GB",
        local_files_only: bool = False,
    ) -> None:
        self.repo_id = repo_id
        self.cache_dir = Path(cache_dir).expanduser() if cache_dir else None
        self.offload_dir = Path(offload_dir)
        self.gpu_memory = gpu_memory
        self.cpu_memory = cpu_memory
        self.local_files_only = local_files_only
        self._pipe: Any | None = None

    def validate(self, request: GenerationRequest) -> None:
        if not request.prompt.strip():
            raise ValueError("A non-empty prompt is required.")
        if request.width < 256 or request.height < 256:
            raise ValueError("Width and height must each be at least 256 pixels.")
        if request.width % 16 or request.height % 16:
            raise ValueError("Wan width and height must be multiples of 16.")
        if request.duration_seconds <= 0:
            raise ValueError("duration_seconds must be positive.")
        if request.duration_seconds > 10:
            raise ValueError("This first adapter profile is limited to 10 seconds per clip.")
        if not request.output_dir:
            raise ValueError("output_dir is required.")

    def load(self) -> Any:
        if self._pipe is not None:
            return self._pipe

        try:
            import torch
            from diffusers import WanPipeline
        except ImportError as exc:
            raise RuntimeError(
                'Wan dependencies are missing. Install the optional extra: pip install -e ".[video,media]"'
            ) from exc

        if not torch.cuda.is_available():
            raise RuntimeError("Wan 2.1 requires a CUDA GPU for this validated runtime profile.")

        self.offload_dir.mkdir(parents=True, exist_ok=True)
        kwargs: dict[str, Any] = {
            "torch_dtype": torch.float16,
            "use_safetensors": True,
            "low_cpu_mem_usage": True,
            "local_files_only": self.local_files_only,
            "device_map": "balanced",
            "max_memory": {0: self.gpu_memory, "cpu": self.cpu_memory},
            "offload_folder": str(self.offload_dir),
        }
        if self.cache_dir:
            kwargs["cache_dir"] = str(self.cache_dir)

        self._pipe = WanPipeline.from_pretrained(self.repo_id, **kwargs)
        return self._pipe

    def generate(self, request: GenerationRequest) -> GenerationResult:
        self.validate(request)
        import torch
        from diffusers.utils import export_to_video

        pipe = self.load()
        fps = int(request.options.get("fps", 8))
        steps = int(request.options.get("num_inference_steps", 8))
        guidance = float(request.options.get("guidance_scale", 5.0))
        target_frames = max(5, int(math.ceil(request.duration_seconds * fps)))
        # Wan temporal compression expects a frame count of 4n+1.
        num_frames = 4 * math.ceil((target_frames - 1) / 4) + 1
        seed = request.seed if request.seed is not None else 42
        generator = torch.Generator(device="cuda").manual_seed(seed)

        with torch.inference_mode():
            result = pipe(
                prompt=request.prompt,
                negative_prompt=request.options.get(
                    "negative_prompt",
                    "cartoon, anime, illustration, distorted face, text, watermark, logo, blurry",
                ),
                height=request.height,
                width=request.width,
                num_frames=num_frames,
                num_inference_steps=steps,
                guidance_scale=guidance,
                generator=generator,
            )

        request.output_dir.mkdir(parents=True, exist_ok=True)
        output_path = request.output_dir / str(
            request.options.get("filename", "wan21_generated.mp4")
        )
        frames = result.frames[0]
        export_to_video(frames, str(output_path), fps=fps)
        if not output_path.is_file() or output_path.stat().st_size < 10_000:
            raise RuntimeError("Video export failed or produced an unexpectedly small MP4.")

        metadata = {
            "model": self.repo_id,
            "width": request.width,
            "height": request.height,
            "frames": len(frames),
            "fps": fps,
            "duration_seconds": round(len(frames) / fps, 3),
            "steps": steps,
            "seed": seed,
            "size_bytes": output_path.stat().st_size,
            "codec_container": "MP4 (verify codec with ffprobe)",
        }
        return GenerationResult(
            engine_id=self.engine_id,
            output_path=output_path,
            metadata=metadata,
        )
