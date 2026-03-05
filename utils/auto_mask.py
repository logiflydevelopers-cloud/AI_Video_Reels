import io
from PIL import Image
from rembg import remove


def generate_background_mask(image_bytes: bytes) -> bytes:
    """
    Generates a background mask for SDXL inpainting.
    - Subject = black
    - Background = white
    """

    # Remove background (RGBA output)
    input_image = Image.open(io.BytesIO(image_bytes)).convert("RGBA")
    removed_bg = remove(input_image)

    # Extract alpha channel
    alpha = removed_bg.split()[-1]

    # Create mask: subject black, background white
    mask = Image.new("L", alpha.size)
    for x in range(alpha.size[0]):
        for y in range(alpha.size[1]):
            mask.putpixel(
                (x, y),
                0 if alpha.getpixel((x, y)) > 0 else 255
            )

    buffer = io.BytesIO()
    mask.save(buffer, format="PNG")
    return buffer.getvalue()
