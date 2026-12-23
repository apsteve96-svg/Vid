# Model and dependency policy

- Keep model weights, checkpoints, generated media, and datasets out of Git.
- Fetch weights from official model repositories at runtime.
- Prefer pinned model revisions after a version has been validated.
- Record model repository, revision, licence, and validation status in the catalogue.
- Do not enable a model for commercial workflows until its licence and usage restrictions have been checked.
- Some model repositories require user authentication or acceptance of terms.
- Never put Hugging Face tokens or other secrets in YAML, notebooks, source files, or commit history. Use environment variables or notebook secrets.
- The model cache is an optimization, not a guarantee of persistence.
