import base64
import cv2
import numpy as np
import torch
from io import BytesIO

from deoldify.visualize import get_image_colorizer
from deoldify import device
from deoldify.device_id import DeviceId

# --------------------------------------------------
# Device setup
# --------------------------------------------------
device.set(DeviceId.GPU if torch.cuda.is_available() else DeviceId.CPU)

_colorizer = None


def load_model():
    global _colorizer
    if _colorizer is None:
        print("🎨 Loading DeOldify Classic colorizer...")
        _colorizer = get_image_colorizer(artistic=False)  # CLASSIC
    return _colorizer


def colorize_base64(image_base64: str) -> str:
    # Decode base64 → bytes
    img_bytes = base64.b64decode(image_base64)

    colorizer = load_model()

    # ✅ PASS BYTES (NOT PIL IMAGE)
    result = colorizer.get_transformed_image(
        BytesIO(img_bytes),
        render_factor=30,
        watermarked=False
    )

    # Convert output → OpenCV
    result = cv2.cvtColor(np.array(result), cv2.COLOR_RGB2BGR)
    _, buffer = cv2.imencode(".png", result)

    return base64.b64encode(buffer).decode("utf-8")
