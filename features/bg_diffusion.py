import time
from utils.image_upload import upload_temp_image, resize_image
from utils.auto_mask import generate_background_mask
from services.fal_client import bg_diffusion_fal_juggernaut


def bg_diffusion(
    image_bytes: bytes,
    prompt: str,
    strength: float = 0.9
):
    """
    BG Diffusion with auto-generated mask.
    """

    if not image_bytes:
        raise ValueError("Image bytes are required")

    if not prompt or not prompt.strip():
        raise ValueError("Background prompt is required")

    strength = max(0.1, min(float(strength), 1.0))
    start_time = time.time()

    # 1️⃣ Resize original image
    resized_image = resize_image(image_bytes)

    # 2️⃣ Auto-generate background mask
    mask_bytes = generate_background_mask(resized_image)

    # 3️⃣ Upload image & mask
    image_url = upload_temp_image(resized_image)
    mask_url = upload_temp_image(mask_bytes)

    # 4️⃣ Call fal.ai inpainting
    result_url = bg_diffusion_fal_juggernaut(
        image_url=image_url,
        mask_url=mask_url,
        prompt=prompt,
        strength=strength
    )

    return {
        "image_url": result_url,
        "provider": "fal.ai",
        "model": "SDXL Inpainting (Auto Mask)",
        "generation_time": round(time.time() - start_time, 2)
    }
