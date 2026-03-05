import os
import cv2
import torch
import base64
import numpy as np
from basicsr.archs.rrdbnet_arch import RRDBNet
from realesrgan import RealESRGANer

print(">>> model.py loading")

# --------------------------------------------------
# IMPORTANT: absolute path (RunPod-safe)
# --------------------------------------------------
MODEL_PATH = "/models/RealESRGAN_x4plus.pth"

print(">>> torch version:", torch.__version__)
print(">>> cuda available:", torch.cuda.is_available())
print(">>> model path exists:", os.path.exists(MODEL_PATH))

_upsampler = None


def get_upsampler(scale=4):
    global _upsampler

    if _upsampler is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

        device = "cuda" if torch.cuda.is_available() else "cpu"
        use_half = device == "cuda"

        print(f">>> Initializing RealESRGAN | device={device} | half={use_half}")

        model = RRDBNet(
            num_in_ch=3,
            num_out_ch=3,
            num_feat=64,
            num_block=23,
            num_grow_ch=32,
            scale=scale
        )

        _upsampler = RealESRGANer(
            scale=scale,
            model_path=MODEL_PATH,
            model=model,
            tile=0,
            tile_pad=10,
            pre_pad=0,
            half=use_half,
            device=device
        )

        print(">>> RealESRGAN initialized successfully")

    return _upsampler


def upscale_base64(image_base64: str, scale=4) -> str:
    img_bytes = base64.b64decode(image_base64)
    np_arr = np.frombuffer(img_bytes, np.uint8)
    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    if img is None:
        raise ValueError("Invalid image input")

    with torch.no_grad():
        output, _ = get_upsampler(scale).enhance(img, outscale=scale)

    success, buffer = cv2.imencode(".png", output)
    if not success:
        raise RuntimeError("Failed to encode output image")

    return base64.b64encode(buffer).decode("utf-8")
