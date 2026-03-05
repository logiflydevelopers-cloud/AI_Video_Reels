import time
from services.fal_client import text_to_video_kling, text_to_video_veo
from services.replicate_client import text_to_video_luma

def text_to_video(prompt: str, mode: str):

    if not prompt or not prompt.strip():
        raise ValueError("Prompt is required")

    if mode == "free":
        video_url = text_to_video_kling(prompt=prompt)
        model_used = "Kling 2.5"

    elif mode == "membership":
        video_url = text_to_video_veo(prompt=prompt)
        model_used = "Veo 3"

    elif mode == "premium":
        video_url = text_to_video_luma(prompt=prompt)
        model_used = "luma Ray"

    else:
        raise ValueError("Invalid mode selected")

    return {
        "video_url": video_url,
        "model": model_used
    }
