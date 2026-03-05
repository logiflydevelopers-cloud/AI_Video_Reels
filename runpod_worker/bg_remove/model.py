import base64
import cv2
import numpy as np
from rembg import remove

def bg_remove_base64(image_base64: str) -> str:
    img_bytes = base64.b64decode(image_base64)

    img = cv2.imdecode(
        np.frombuffer(img_bytes, np.uint8),
        cv2.IMREAD_UNCHANGED
    )

    if img is None:
        raise ValueError("Invalid image")

    # rembg expects bytes
    result = remove(img_bytes)

    # Encode PNG with alpha
    return base64.b64encode(result).decode("utf-8")
