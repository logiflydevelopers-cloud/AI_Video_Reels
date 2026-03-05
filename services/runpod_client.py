import base64
import time
import requests
import os
import certifi

from config import (
    RUNPOD_API_KEY,
    RUNPOD_UPSCALE_ENDPOINT_ID,
    RUNPOD_ENHANCE_ENDPOINT_ID,
    RUNPOD_FACE_SWAP_ENDPOINT_ID,
    RUNPOD_COLORIZE_ENDPOINT_ID,
    RUNPOD_BG_REMOVE_ENDPOINT_ID,
)
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

logger = logging.getLogger(__name__)

# ------------------------------------------------------------------
# Fix HTTPS / SSL issues on Windows
# ------------------------------------------------------------------
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

HEADERS = {
    "Authorization": f"Bearer {RUNPOD_API_KEY.strip()}",
    "Content-Type": "application/json",
    "Accept": "application/json",
}

# ------------------------------------------------------------------
# INTERNAL: submit + poll helper (GENERIC)
# ------------------------------------------------------------------
def _submit_and_wait(endpoint_id: str, payload: dict) -> bytes:
    logger.info(f"Calling RunPod endpoint: {endpoint_id}")
    logger.info(f"POST URL: https://api.runpod.ai/v2/{endpoint_id}/run")


    base_url = f"https://api.runpod.ai/v2/{endpoint_id}"

    submit_resp = requests.post(
        f"{base_url}/run",
        headers=HEADERS,
        json=payload,
        timeout=60,
    )

    if submit_resp.status_code != 200:
        raise RuntimeError(submit_resp.text)

    job_id = submit_resp.json().get("id")
    if not job_id:
        raise RuntimeError("Invalid RunPod submit response")

    for _ in range(180):  # ~3 minutes
        status_resp = requests.get(
            f"{base_url}/status/{job_id}",
            headers=HEADERS,
            timeout=60,
        )

        status_data = status_resp.json()
        status = status_data.get("status")

        if status == "COMPLETED":
            output = status_data.get("output", {})
            image_b64 = output.get("image_base64")
            if not image_b64:
                raise RuntimeError(f"Invalid output: {status_data}")
            return base64.b64decode(image_b64)

        if status == "FAILED":
            raise RuntimeError(f"RunPod job failed: {status_data}")

        time.sleep(1)

    raise TimeoutError("RunPod job timed out")

# ------------------------------------------------------------------
# IMAGE UPSCALE (Real-ESRGAN)
# ------------------------------------------------------------------
def run_upscale(image_bytes: bytes, scale: int = 4) -> bytes:
    payload = {
        "input": {
            "image_base64": base64.b64encode(image_bytes).decode(),
            "scale": scale,
        }
    }
    return _submit_and_wait(RUNPOD_UPSCALE_ENDPOINT_ID, payload)

# ------------------------------------------------------------------
# FACE ENHANCE (GFPGAN)
# ------------------------------------------------------------------
def run_enhance(image_bytes: bytes) -> bytes:
    payload = {
        "input": {
            "image_base64": base64.b64encode(image_bytes).decode(),
        }
    }
    return _submit_and_wait(RUNPOD_ENHANCE_ENDPOINT_ID, payload)

# ------------------------------------------------------------------
# IMAGE COLORIZE
# ------------------------------------------------------------------
def run_colorize(image_bytes: bytes) -> bytes:
    payload = {
        "input": {
            "image_base64": base64.b64encode(image_bytes).decode(),
        }
    }
    return _submit_and_wait(RUNPOD_COLORIZE_ENDPOINT_ID, payload)


# ------------------------------------------------------------------
# FACE SWAP
# ------------------------------------------------------------------
def run_face_swap(source_bytes: bytes, target_bytes: bytes) -> bytes:
    payload = {
        "input": {
            "source_image_base64": base64.b64encode(source_bytes).decode(),
            "target_image_base64": base64.b64encode(target_bytes).decode(),
        }
    }
    return _submit_and_wait(RUNPOD_FACE_SWAP_ENDPOINT_ID, payload)

# ------------------------------------------------------------------
# BACKGROUND REMOVE (rembg)
# ------------------------------------------------------------------
def run_bg_remove(image_bytes: bytes) -> bytes:
    payload = {
        "input": {
            "image_base64": base64.b64encode(image_bytes).decode(),
        }
    }
    return _submit_and_wait(RUNPOD_BG_REMOVE_ENDPOINT_ID, payload)
