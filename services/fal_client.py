import os
import fal_client
from dotenv import load_dotenv

load_dotenv()

# =================================================
# Text-To-Video
# =================================================

KLING_MODEL_ID = "fal-ai/kling-video/v2.5-turbo/pro/text-to-video"

def text_to_video_kling (prompt: str):
    
    if not os.getenv("FAL_KEY"):
        raise EnvironmentError("FAL_KEY not found in environment")
    
    arguments = {
        "prompt": prompt,
        "duration": 5,
        "aspect_ratio": "9:16",
        "negative_prompt": "blur, distort, and low quality",
        "cfg_scale": 0.5
    }

    try:
        result = fal_client.subscribe(
            KLING_MODEL_ID,
            arguments=arguments
        )

        video = result.get("video")
        if not video:
            raise RuntimeError(f"No video returned from fal.ai: {result}")

        return video["url"]

    except Exception as e:
        raise RuntimeError(f"fal.ai Kling 2.5 failed: {e}")
    
# Veo 3 Model
VEO3_MODEL_ID = "fal-ai/veo3/fast"

def text_to_video_veo (prompt: str):
    
    if not os.getenv("FAL_KEY"):
        raise EnvironmentError("FAL_KEY not found in environment")
    
    arguments = {
        "prompt": prompt,
        "aspect_ratio": "9:16",
        "duration": "6s",
        "resolution": "720p",
        "generate_audio": True
    }

    try:
        result = fal_client.subscribe(
            VEO3_MODEL_ID,
            arguments=arguments
        )

        video = result.get("video")
        if not video:
            raise RuntimeError(f"No video returned from fal.ai: {result}")

        return video["url"]

    except Exception as e:
        raise RuntimeError(f"fal.ai Kling 2.5 failed: {e}")
    
# =================================================
# Image-To-Video
# =================================================

WAN_MODEL_ID = "fal-ai/wan-i2v"

def image_to_video_wan (prompt: str, image_url: str):
    
    if not os.getenv("FAL_KEY"):
        raise EnvironmentError("FAL_KEY not found in environment")
    
    arguments = {
        "prompt": prompt,
        "negative_prompt": "bright colors, overexposed, static, blurred details, subtitles, style, artwork, painting, picture, still, overall gray, worst quality, low quality, JPEG compression residue, ugly, incomplete, extra fingers, poorly drawn hands, poorly drawn faces, deformed, disfigured, malformed limbs, fused fingers, still picture, cluttered background, three legs, many people in the background, walking backwards",
        "image_url": image_url,
        "num_frames": 81,
        "frames_per_second": 16,
        "resolution": "720p",
        "num_inference_steps": 30,
        "guide_scale": 5,
        "shift": 5,
        "enable_safety_checker": True,
        "enable_prompt_expansion": False,
        "acceleration": "regular",
        "aspect_ratio": "9:16"
        }

    try:
        result = fal_client.subscribe(
            WAN_MODEL_ID,
            arguments=arguments
        )

        video = result.get("video")
        if not video:
            raise RuntimeError(f"No video returned from fal.ai: {result}")

        return video["url"]

    except Exception as e:
        raise RuntimeError(f"fal.ai Kling 2.5 failed: {e}")
    

# =================================================
# BG DIFFUSION (Juggernaut Flux – Image-to-Image)
# =================================================

BG_DIFFUSION_MODEL_ID = "rundiffusion-fal/juggernaut-flux/pro/image-to-image"


def bg_diffusion_fal_juggernaut(
    image_url: str,
    prompt: str,
    strength: float = 0.95
):
    """
    Background diffusion using Juggernaut Flux (image-to-image).
    NOTE: No mask support. Entire image is affected.
    """

    if not os.getenv("FAL_KEY"):
        raise EnvironmentError("FAL_KEY not found in environment")

    arguments = {
        "image_url": image_url,
        "prompt": prompt,
        "strength": strength,
        "num_inference_steps": 40,
        "guidance_scale": 3.5,
        "num_images": 1,
        "enable_safety_checker": True,
        "output_format": "png",
    }

    try:
        result = fal_client.subscribe(
            BG_DIFFUSION_MODEL_ID,
            arguments=arguments
        )

        images = result.get("images")
        if not images:
            raise RuntimeError(f"No images returned from fal.ai: {result}")

        return images[0]["url"]

    except Exception as e:
        raise RuntimeError(f"fal.ai Juggernaut diffusion failed: {e}")

# =================================================
# Image-To-Video (more than one image)
# =================================================

KLING_ELEMENT_MODEL_ID = "fal-ai/kling-video/v1.6/standard/elements"

def image_to_video_kling_element (prompt: str, image_url: list):
    
    if not os.getenv("FAL_KEY"):
        raise EnvironmentError("FAL_KEY not found in environment")
    
    arguments = {
        "prompt": prompt,
        "image_url": [],
        "duration": 5,
        "aspect_ratio": "9:16"
        }

    try:
        result = fal_client.subscribe(
            KLING_ELEMENT_MODEL_ID,
            arguments=arguments
        )

        video = result.get("video")
        if not video:
            raise RuntimeError(f"No video returned from fal.ai: {result}")

        return video["url"]

    except Exception as e:
        raise RuntimeError(f"fal.ai Kling 2.5 failed: {e}")