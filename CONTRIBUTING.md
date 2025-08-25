# Contributing

## Dev setup
- Place this repo under `ComfyUI/custom_nodes/ComfyUI-KrakenTools`.
- Restart ComfyUI after changes to Python or `web/kraken.js`.

## Coding guidelines
- Python: docstrings, type hints where helpful, deterministic behavior.
- Avoid heavy deps; rely on `numpy` and `Pillow`.
- Prefer tiling over giant tensors to be VRAM-friendly.

## Pull requests
- One focused change per PR.
- Update `CHANGELOG.md` when appropriate.
