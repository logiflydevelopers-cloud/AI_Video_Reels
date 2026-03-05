from services.runpod_client import run_colorize
import time

def colorize(image_bytes: bytes) -> dict:
    start = time.time()

    # run_colorize ALREADY returns image bytes
    output_bytes = run_colorize(image_bytes)

    return {
        "image_bytes": output_bytes,
        "model": "DeOldify Classic (ColorizeStable)",
        "generation_time": round(time.time() - start, 2),
    }
