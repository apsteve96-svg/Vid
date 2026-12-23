# Cloud runtime and Android workflow

## Recommended first execution path

Use a notebook-based GPU runtime first. It is the most realistic zero-cost starting point, but it is not a permanent server.

1. Open the repository on GitHub from the Android browser.
2. Import or upload the notebook from `notebooks/` into Kaggle or Colab.
3. Enable a GPU only if one is offered to the account.
4. Enable internet access if the platform permits it.
5. Run the environment check and FFmpeg smoke test first.
6. Download one model only after confirming available disk and GPU memory.
7. Generate a short low-resolution test clip.
8. Download finished MP4 files to the phone before the runtime stops.

## Cache behavior

Set `HF_HOME` to a persistent mounted directory when the notebook provider offers one. If the runtime is ephemeral, the cache disappears with the session and models may need to be downloaded again. The model manager reuses files when the cache survives.

## Zero-cost caveat

Free GPU quotas, queue priority, session duration, storage, and internet access can change. No architecture can promise unlimited free video generation. The app must report unavailable compute clearly rather than silently switching to a paid service.

## Android

The phone is the control and review device. Heavy diffusion inference should run in the cloud. Do not expect Android's 8 GB physical RAM (or virtual RAM extension) to substitute for GPU VRAM.
