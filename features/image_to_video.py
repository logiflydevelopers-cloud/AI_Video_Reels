import time
from services.fal_client import image_to_video_wan
from services.replicate_client import image_to_video_hailuo

def image_to_video(image_url: str, image_bytes: bytes, prompt: str, mode: str):

    if not prompt or not prompt.strip():
        raise ValueError("Prompt is required")

    if mode == "free":
        if not image_url:
            raise ValueError("image_url is required for free mode")

        video_url = image_to_video_wan(
            prompt=prompt,
            image_url=image_url
        )
        model_used = "Wan 2.1"

    elif mode == "premium":
        if not image_bytes:
            raise ValueError("image_bytes required for premium mode")

        video_url = image_to_video_hailuo(
            image_bytes,
            prompt
        )
        model_used = "Hailuo"

    else:
        raise ValueError("Invalid mode selected")

    return {
        "video_url": video_url,
        "model": model_used
    }