import time
import os
import tempfile
from dotenv import load_dotenv

load_dotenv()
import replicate

TEXT_TO_VIDEO_MODEL = "luma/ray-2-540p"

# =========================================================
# INTERNAL UTILITIES
# =========================================================

def _check_replicate_key():
    if not os.getenv("REPLICATE_API_TOKEN"):
        raise EnvironmentError("REPLICATE_API_TOKEN not found in environment")


def _extract_url(output):
    if isinstance(output, list) and len(output) > 0:
        item = output[0]
        return item.url if hasattr(item, "url") else item
    if hasattr(output, "url"):
        return output.url
    return output

def text_to_video_luma(prompt: str):

    _check_replicate_key()

    if not prompt:
        raise ValueError("prompt is required")

    output = replicate.run(
        TEXT_TO_VIDEO_MODEL,
        input={
            "loop": False,
            "prompt": prompt,
            "duration": 5,
            "aspect_ratio": "9:16"
        }
    )

    # Handle FileOutput correctly
    if isinstance(output, list):
        first = output[0]
        return first.url if hasattr(first, "url") else first

    # Single FileOutput
    if hasattr(output, "url"):
        return output.url

    return output



IMAGE_TO_VIDEO_MODEL = "minimax/hailuo-02-fast"

def image_to_video_hailuo(image_bytes: bytes, prompt: str):

    if not image_bytes:
        raise ValueError("Image bytes required")

    if not os.getenv("REPLICATE_API_TOKEN"):
        raise EnvironmentError("REPLICATE_API_TOKEN not found")

    start_time = time.time()

    # Save bytes → temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
        tmp.write(image_bytes)
        tmp_path = tmp.name

    try:
        with open(tmp_path, "rb") as f:
            output = replicate.run(
                IMAGE_TO_VIDEO_MODEL,
                input={
                    "prompt": prompt,
                    "go_fast": False,
                    "duration": 6,
                    "resolution": "512P",
                    "prompt_optimizer": True,
                    "first_frame_image": f
                }
            )

        # Normalize output → URL
        if isinstance(output, list) and len(output) > 0:
            item = output[0]
            video_url = item.url if hasattr(item, "url") else item
        elif hasattr(output, "url"):
            video_url = output.url
        else:
            raise RuntimeError(f"Unexpected output: {output}")

        return video_url

    except Exception as e:
        raise RuntimeError(f"Image → Video failed: {e}")

    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)