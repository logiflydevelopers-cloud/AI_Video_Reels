from services.runpod_client import run_bg_remove
import time

def bg_remove(image_bytes: bytes) -> dict:
    start = time.time()

    output_bytes = run_bg_remove(image_bytes)

    return {
        "image_bytes": output_bytes,
        "model": "rembg (u2net)",
        "generation_time": round(time.time() - start, 2)
    }
