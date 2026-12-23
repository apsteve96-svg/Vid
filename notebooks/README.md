# Cloud notebooks

The notebook entry point will be added after the initial runtime profile is validated. The first notebook should:

1. print Python, CUDA, GPU, VRAM, disk, and internet diagnostics;
2. install the package from this repository;
3. verify FFmpeg;
4. run a short assembly test using generated color/test clips;
5. optionally download one model from the catalogue;
6. run generation only through a validated engine adapter;
7. package MP4 and logs for download to Android.

Do not run large model downloads before checking available storage and GPU memory.
