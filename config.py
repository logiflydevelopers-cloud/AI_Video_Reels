import os
from dotenv import load_dotenv

load_dotenv()

RUNPOD_API_KEY = os.getenv("RUNPOD_API_KEY")

RUNPOD_UPSCALE_ENDPOINT_ID = os.getenv("RUNPOD_UPSCALE_ENDPOINT_ID")
RUNPOD_ENHANCE_ENDPOINT_ID = os.getenv("RUNPOD_ENHANCE_ENDPOINT_ID")
RUNPOD_FACE_SWAP_ENDPOINT_ID = os.getenv("RUNPOD_FACE_SWAP_ENDPOINT_ID")
RUNPOD_COLORIZE_ENDPOINT_ID = os.getenv("RUNPOD_COLORIZE_ENDPOINT_ID")
RUNPOD_BG_REMOVE_ENDPOINT_ID = os.getenv("RUNPOD_BG_REMOVE_ENDPOINT_ID")


def _require(name: str, value: str):
    if not value:
        raise RuntimeError(f"{name} is missing in .env")

