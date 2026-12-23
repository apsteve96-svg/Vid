# AFRICREATOR STUDIO — Architecture

## 1. Goals

Build a modular video-production system that can be controlled from Android and run expensive inference on temporary cloud GPU sessions. The system must remain useful when one provider is unavailable.

## 2. High-level components

```text
Android browser
    |
    v
Project / Job interface (phase 2)
    |
    v
Pipeline Orchestrator
    |-- Prompt & Scene Planner
    |-- Engine Registry
    |     |-- Wan adapter (planned)
    |     |-- LTX adapter (planned)
    |     |-- ComfyUI adapter (planned)
    |-- Presenter / Lip-sync adapters (optional)
    |-- Voice / TTS adapter (optional)
    |-- Transcription adapter (optional)
    |-- FFmpeg post-production
    |
    +--> Model Manager --> Hugging Face Hub / approved model sources
    |                    --> persistent cache when available
    |
    +--> Runtime storage --> MP4 / audio / subtitles / project metadata
```

## 3. Engine contract

Every video engine should implement the same conceptual operations:

- report its identifier and capabilities;
- validate a generation request;
- check required model files and runtime dependencies;
- generate a video from a normalized request;
- return a structured result with output path, metadata, and logs.

Adapters must not assume a particular GPU provider. Runtime-specific setup belongs in profiles or adapter configuration.

## 4. Model lifecycle (BOTH)

1. Read the model catalogue.
2. Check whether the model exists in the configured cache.
3. If present and valid, reuse it.
4. If absent, download from the configured upstream repository.
5. Verify the download completed and record the resolved revision.
6. Keep cache between jobs when the provider supports persistent storage.
7. If the runtime is ephemeral, allow re-download and instruct the user to preserve outputs separately.

No model weights belong in Git. Large weights should be fetched at runtime from their official host.

## 5. Runtime profiles

- **Kaggle:** notebook-first batch execution; GPU availability, internet access, disk, and session limits vary.
- **Colab:** notebook-first alternative; free GPU is not guaranteed.
- **Local Android:** user interface and lightweight orchestration only. The phone's 8 GB physical RAM is not treated as sufficient for large diffusion video models.
- **Future hosted worker:** optional, only if a sustainable free or paid compute option is explicitly chosen.

## 6. Media pipeline

Canonical internal project representation should include:
- project ID and creation time;
- aspect ratio and target resolution;
- ordered scenes with prompt, duration, and optional reference media;
- generated clip paths;
- voice-over and music paths;
- subtitle file;
- final render path and export settings.

FFmpeg is the deterministic post-production layer: normalize clip dimensions/frame rate, concatenate scenes, mix audio, burn or mux subtitles, and export MP4.

## 7. Reliability and safety

- Each stage writes logs and a status record.
- Failed engine jobs must not erase successful intermediate clips.
- Outputs are stored outside the model cache.
- Validate file paths and media types before processing.
- Do not expose secrets in logs.
- Model downloads must use pinned revisions for reproducible production once validated.
- Respect model licences, voice rights, and consent for face/voice likenesses.

## 8. Delivery milestones

1. **Foundation (this commit):** project structure, registry, catalogue, model cache utility, CLI.
2. **Runtime validation:** Kaggle notebook, environment diagnostics, FFmpeg test render.
3. **First generation adapter:** choose one model/runtime combination and validate it end-to-end.
4. **Second engine:** add a genuinely interchangeable adapter and fallback selection.
5. **Presenter pipeline:** TTS, portrait animation/lip-sync, subtitles.
6. **Android control panel:** project creation, job status, upload/download.
7. **Automation:** queued multi-scene jobs, resumable execution, output packaging.

A milestone is complete only after a real run and saved test evidence.
