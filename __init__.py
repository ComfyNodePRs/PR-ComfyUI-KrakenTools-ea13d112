"""
ComfyUI-KrakenTools
MIT License © 2025 The Kraken (@KrakenUnbound)
https://github.com/<your-user>/ComfyUI-KrakenTools
"""

from .flux_latent import KrakenFluxEmptyLatentImage
from .resolution_helper import KrakenResolutionHelper
from .upscale_tile_calc import KrakenUpscaleTileCalc

NODE_CLASS_MAPPINGS = {
    "KrakenFluxEmptyLatentImage": KrakenFluxEmptyLatentImage,
    "KrakenResolutionHelper": KrakenResolutionHelper,
    "KrakenUpscaleTileCalc": KrakenUpscaleTileCalc,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "KrakenFluxEmptyLatentImage": "🦑 Kraken Flux Empty Latent Image",
    "KrakenResolutionHelper": "🦑 Kraken Resolution Helper (Exact)",
    "KrakenUpscaleTileCalc": "🦑 Kraken Upscale & Tile Calc",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]

WEB_DIRECTORY = "./web"
