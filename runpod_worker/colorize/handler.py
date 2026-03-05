import runpod
from model import colorize_base64


def handler(event):
    try:
        image_base64 = event["input"].get("image_base64")
        if not image_base64:
            raise ValueError("image_base64 is required")

        output = colorize_base64(image_base64)

        return {
            "image_base64": output,
            "model": "DeOldify Classic (ColorizeStable)",
        }

    except Exception as e:
        return {
            "error": str(e)
        }


runpod.serverless.start({"handler": handler})
