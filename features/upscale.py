from services.runpod_client import run_upscale
import time

def upscale(image_bytes: bytes, scale: int = 4) -> dict:
    start = time.time()

    output_bytes = run_upscale(image_bytes, scale)

    return {
        "image_bytes": output_bytes,
        "model": "Real-ESRGAN x4",
        "scale": scale,
        "generation_time": round(time.time() - start, 2)
    }
