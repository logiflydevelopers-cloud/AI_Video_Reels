import runpod
import traceback

print("🔥 Upscale worker booting...")

# --------------------------------------------------
# Safe import with visibility
# --------------------------------------------------
try:
    from model import upscale_base64
    print("✅ model.py imported successfully")
except Exception as e:
    print("❌ Failed to import model.py")
    print(traceback.format_exc())
    raise


# --------------------------------------------------
# RunPod handler
# --------------------------------------------------
def handler(event):
    try:
        print("➡️ Handler invoked")

        input_data = event.get("input", {})
        image_base64 = input_data["image_base64"]
        scale = input_data.get("scale", 4)

        print(f"🧠 Upscaling image | scale={scale}")

        result_base64 = upscale_base64(image_base64, scale)

        print("✅ Upscale completed")

        return {
            "image_base64": result_base64,
            "model": "Real-ESRGAN x4",
            "scale": scale
        }

    except Exception as e:
        print("❌ Error inside handler")
        print(traceback.format_exc())
        raise


# --------------------------------------------------
# RunPod serverless start (MUST be last)
# --------------------------------------------------
runpod.serverless.start({
    "handler": handler
})
