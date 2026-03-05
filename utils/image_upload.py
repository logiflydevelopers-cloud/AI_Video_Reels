import fal_client
import tempfile
import os
from PIL import Image
import io
import traceback


def upload_temp_image(image_bytes: bytes) -> str:
    """
    Save image bytes to a temp file and upload via fal.ai CDN.
    Returns a public image URL.
    Debug-safe and fal-client version safe.
    """

    if not image_bytes:
        raise ValueError("Image bytes are empty")

    tmp_path = None

    try:
        # 1️⃣ Write bytes to temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
            tmp.write(image_bytes)
            tmp_path = tmp.name

        # 2️⃣ Upload via fal-client (expects FILE PATH)
        upload = fal_client.upload_file(tmp_path)

        # 🔍 DEBUG: see exact fal response
        print("🔍 fal_client.upload_file RAW RESPONSE:", upload)
        print("🔍 TYPE:", type(upload))

        # 3️⃣ Normalize response across fal-client versions
        if isinstance(upload, str):
            return upload

        if isinstance(upload, dict):
            # common cases
            if "url" in upload:
                return upload["url"]

            if "data" in upload and isinstance(upload["data"], dict):
                if "url" in upload["data"]:
                    return upload["data"]["url"]

        # 4️⃣ If none matched, fail loudly
        raise RuntimeError(f"Unexpected fal upload response: {upload}")

    except Exception:
        print("❌ FULL TRACEBACK BELOW")
        traceback.print_exc()
        raise

    finally:
        # 5️⃣ Always cleanup temp file
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except Exception:
                pass


def resize_image(image_bytes: bytes, max_size=1024) -> bytes:
    """
    Resize image to max_size (preserving aspect ratio)
    and return JPEG bytes (SDXL-safe).
    """
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img.thumbnail((max_size, max_size))

    buffer = io.BytesIO()
    img.save(buffer, format="JPEG", quality=90)
    return buffer.getvalue()
