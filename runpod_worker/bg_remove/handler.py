import runpod
from model import bg_remove_base64

def handler(event):
    try:
        image_base64 = event["input"]["image_base64"]

        output = bg_remove_base64(image_base64)

        return {
            "image_base64": output,
            "model": "rembg (u2net)"
        }

    except Exception as e:
        return {"error": str(e)}

runpod.serverless.start({"handler": handler})
