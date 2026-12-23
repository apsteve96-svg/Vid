# AFRICREATOR STUDIO — Architecture

## 1. Goals

Build a modular video-production system controlled from Android, with expensive inference on temporary cloud GPU sessions. The system must remain useful when one provider is unavailable.

## 2. High-level components

```text
Android browser / phone
    |
Project / Job interface (planned)
    |
Pipeline Orchestrator
    |-- Prompt & Scene Planner
    |-- Engine Registry
    |     |-- Wan 2.1 T2V adapter (implemented; short T4 smoke test passed)
    |     |-- LTX adapter (planned)
    |     |-- ComfyUI adapter (planned)
    |-- Presenter consistency / lip-sync (planned)
    |-- Voice / TTS (planned)
    |-- Transcription / subtitles (planned)
    |-- FFmpeg post-production (planned)
    |
Model Manager --> Hugging Face Hub --> runtime cache
    |
Runtime storage --> clips / audio / subtitles / final MP4
```

## 3. Engine contract

Every video engine implements a common request/result contract. It validates the request, checks runtime requirements, generates a clip and returns output metadata.

Wan is loaded lazily so importing the application does not require GPU libraries. The adapter uses FP16 and Accelerate's balanced device placement with a bounded GPU/CPU memory map. It reuses the Hugging Face cache and can be configured for offline-only loading.

## 4. Model lifecycle (BOTH)

1. Read the model catalogue.
2. Reuse a valid cache when present.
3. Otherwise download from the configured upstream repository.
4. Verify completion and record the revision.
5. Persist cache only when the runtime offers durable storage.
6. Keep model weights outside Git.

## 5. Validated Wan profile

- Runtime: Google Colab, NVIDIA Tesla T4, 14.56 GiB VRAM.
- Versions observed: PyTorch 2.14.1+cu130, Diffusers 0.43.0, Transformers 5.24.1, Hugging Face Hub 1.33.0.
- Precision: FP16.
- Device map: balanced; observed text encoder on CPU, Transformer and VAE on GPU.
- Smoke output: H.264 MP4, 832×480, 9 frames at 8 fps, 1.125 seconds, 44,126 bytes.
- This proves one short inference/export run only. It is not a long-form performance or quality benchmark.

## 6. Media pipeline

A project stores ordered scenes, prompts, dimensions, duration, seed, generated clips, voice, music, subtitles and final render settings. FFmpeg will normalize frame rate and dimensions, concatenate scenes, mix audio and export MP4.

## 7. Reliability and safety

- Each stage writes logs and a status record.
- Failed jobs must not erase successful intermediate clips.
- Outputs stay outside the model cache.
- Validate file paths and media types.
- Never expose tokens in logs or Git.
- Respect model licences and consent for face/voice likenesses.
- Free GPU sessions can be interrupted; save outputs outside the runtime.

## 8. Roadmap

1. Foundation and diagnostics.
2. Wan adapter and short real GPU inference: smoke test passed.
3. Benchmark longer clips and improve quality/resumability.
4. Add a second interchangeable video engine.
5. Add TTS, subtitles and consent-aware lip-sync.
6. Build Android-friendly project/job interface.
7. Add multi-scene orchestration and packaging.
