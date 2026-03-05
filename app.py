import streamlit as st
from PIL import Image
import io
import requests
import time

from features.text_to_video import text_to_video
from features.image_to_video import image_to_video
from features.bg_diffusion import bg_diffusion_fal_juggernaut
from features.bg_remove import bg_remove
from features.upscale import upscale
from features.colorize import colorize
from utils.image_upload import upload_temp_image


# --------------------------------------------------
# Page config
# --------------------------------------------------
st.set_page_config(page_title="AI Image Studio", layout="centered")

# --------------------------------------------------
# Session State Navigation
# --------------------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"


def go_to(page_name: str):
    st.session_state.page = page_name


# --------------------------------------------------
# HOME SCREEN
# --------------------------------------------------
def home_screen():
    st.title("AI Image Studio")
    st.write("Choose a feature to get started")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Text → Video"):
            go_to("text_to_video")

        if st.button("Background Remove"):
            go_to("bg_remove")

        if st.button("BG Diffusion"):
            go_to("bg_diffusion")

    with col2:
        if st.button("Image → Video"):
            go_to("image_to_video")

        if st.button("Image Upscale"):
            go_to("upscale")

        if st.button("Colorize Photo"):
            go_to("colorize")


# --------------------------------------------------
# TEXT → VIDEO SCREEN
# --------------------------------------------------
def text_to_video_screen():
    st.button("Back", on_click=go_to, args=("home",))

    st.header("Text → Video")
    st.write("Generate videos from text prompts")

    prompt = st.text_area("Enter your prompt", height=120)

    # MODE SELECTOR
    mode = st.selectbox(
        "Select Generation Mode",
        ["free", "premium", "membership"]
    )

    if st.button("Generate Video"):
        if not prompt.strip():
            st.error("Prompt cannot be empty")
            return

        with st.spinner("Generating video... This may take some time ⏳"):
            try:
                result = text_to_video(prompt, mode)

                video_url = result.get("video_url")
                model = result.get("model")

                if not video_url:
                    st.error("No video URL received")
                    return

                st.video(video_url)

                st.success(
                    f"Model: {model}"
                )

            except Exception as e:
                st.error(f"Error generating video: {e}")


# --------------------------------------------------
# IMAGE → VIDEO SCREEN
# --------------------------------------------------
def image_to_video_screen():
    st.button("Back", on_click=go_to, args=("home",))

    st.header("Image → Video")
    st.write("Generate videos from image")

    # Upload original image
    image_file = st.file_uploader(
        "Upload image",
        type=["jpg", "jpeg", "png"],
        help="Upload the image you want to modify"
    )

    if not image_file:
        st.info("Please upload an image to continue.")
        return

    # Get image bytes ONCE
    image_bytes = image_file.getvalue()

    st.image(
        image_file,
        caption="Original Image",
        use_container_width=True
    )

    st.divider()

    prompt = st.text_area("Enter your prompt", height=120)

    # Only needed for free mode (fal.ai)
    image_url = upload_temp_image(image_bytes)

    # MODE SELECTOR
    mode = st.selectbox(
        "Select Generation Mode",
        ["free", "premium", "membership"]
    )

    if st.button("Generate Video"):
        if not prompt.strip():
            st.error("Prompt cannot be empty")
            return

        with st.spinner("Generating video... This may take some time ⏳"):
            try:
                result = image_to_video(
                    image_url=image_url,
                    image_bytes=image_bytes,
                    prompt=prompt,
                    mode=mode
                )

                video_url = result.get("video_url")
                model = result.get("model")

                if not video_url:
                    st.error("No video URL received")
                    return

                st.video(video_url)
                st.success(f"Model: {model}")

            except Exception as e:
                st.error(f"Error generating video: {e}")

# --------------------------------------------------
# BG DIFFUSION SCREEN
# --------------------------------------------------
def bg_diffusion_screen():
    st.button("Back", on_click=go_to, args=("home",))

    st.header("BG Diffusion")
    st.write(
        "Modify the image using AI image-to-image diffusion. "
        "Higher strength changes the background more aggressively."
    )

    st.warning(
        "⚠️ This mode does NOT use a mask. "
        "Very high strength may slightly alter the subject."
    )

    # Upload original image
    image_file = st.file_uploader(
        "Upload image",
        type=["jpg", "jpeg", "png"],
        help="Upload the image you want to modify"
    )

    if not image_file:
        st.info("Please upload an image to continue.")
        return

    st.image(
        image_file,
        caption="Original Image",
        use_container_width=True
    )

    st.divider()

    # Background prompt
    prompt = st.text_area(
        "Describe the desired background / scene",
        height=100,
        placeholder="e.g. cinematic studio background, soft lighting, shallow depth of field"
    )

    # Strength slider (Juggernaut-safe range)
    strength = st.slider(
        "Diffusion strength",
        min_value=0.75,
        max_value=0.95,
        value=0.88,
        step=0.02,
        help="Higher values modify the image more aggressively"
    )

    st.caption("Tip: 0.82–0.90 preserves the subject best")

    # Generate button
    generate = st.button(
        "Generate",
        type="primary",
        use_container_width=True
    )

    if generate:
        if not prompt.strip():
            st.error("Description cannot be empty")
            return

        with st.spinner("Generating image..."):
            try:
                # 1️⃣ Upload image and get URL
                image_url = upload_temp_image(image_file.getvalue())

                # 2️⃣ Run Juggernaut Flux diffusion
                output_url = bg_diffusion_fal_juggernaut(
                    image_url=image_url,
                    prompt=prompt,
                    strength=strength
                )

                st.divider()
                st.image(
                    output_url,
                    caption="AI Generated Image",
                    use_container_width=True
                )

                st.success("Generation completed using Juggernaut Flux")

            except Exception as e:
                st.error("BG Diffusion failed")
                st.exception(e)


# --------------------------------------------------
# BACKGROUND REMOVER SCREEN
# --------------------------------------------------
def bg_remove_screen():
    st.button("Back", on_click=go_to, args=("home",))
    st.header("Background Remove")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

    if not uploaded_file:
        st.info("Please upload an image.")
        return

    st.image(uploaded_file, use_container_width=True)
    st.divider()

    if st.button("Remove Background", type="primary", use_container_width=True):
        with st.spinner("Removing background on GPU..."):
            try:
                result = bg_remove(uploaded_file.getvalue())

                image = Image.open(io.BytesIO(result["image_bytes"]))
                st.image(image, caption="Background Removed", use_container_width=True)

                st.download_button(
                    "Download PNG",
                    result["image_bytes"],
                    "bg_removed.png",
                    "image/png",
                    use_container_width=True
                )

                st.success(
                    f"Model: {result['model']} | "
                    f"Time: {result['generation_time']}s"
                )

            except Exception as e:
                st.error("Background removal failed")
                st.exception(e)

# --------------------------------------------------
# IMAGE UPSCALE SCREEN
# --------------------------------------------------
def upscale_screen():
    st.button("Back", on_click=go_to, args=("home",))
    st.header("Image Upscale (Real-ESRGAN x4)")

    uploaded_file = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

    if not uploaded_file:
        st.info("Please upload an image.")
        return

    st.image(uploaded_file, caption="Original Image", use_container_width=True)
    st.divider()

    if st.button("Upscale Image (4×)", type="primary", use_container_width=True):
        with st.spinner("Upscaling image on GPU..."):
            try:
                result = upscale(uploaded_file.getvalue(), scale=4)

                image = Image.open(io.BytesIO(result["image_bytes"]))
                st.image(
                    image,
                    caption="Upscaled Image",
                    use_container_width=True
                )

                st.download_button(
                    "Download Upscaled Image",
                    result["image_bytes"],
                    "upscaled.png",
                    "image/png",
                    use_container_width=True
                )

                st.success(
                    f"Model: {result['model']} | "
                    f"Scale: {result['scale']}× | "
                    f"Time: {result['generation_time']}s"
                )

            except Exception as e:
                st.error("Image upscaling failed")
                st.exception(e)

# # --------------------------------------------------
# # COLORIZE IMAGE SCREEN (DEOLDIFY)
# # --------------------------------------------------
def colorize_screen():
    st.button("⬅ Back", on_click=go_to, args=("home",))
    st.header("Photo Colorization")

    uploaded_file = st.file_uploader(
        "Upload black & white photo",
        type=["jpg", "jpeg", "png"]
    )

    if not uploaded_file:
        st.info("Please upload an image.")
        return

    st.image(uploaded_file, use_container_width=True)
    st.divider()

    if st.button("Colorize", type="primary", use_container_width=True):
        with st.spinner("Colorizing image..."):
            start = time.time()

            # Send to RunPod (modern colorize)
            result = colorize(uploaded_file.getvalue())

            generation_time = round(time.time() - start, 2)

            image = Image.open(io.BytesIO(result["image_bytes"]))
            st.image(image, use_container_width=True)

            st.download_button(
                "⬇ Download",
                result["image_bytes"],
                "colorized.png",
                "image/png",
                use_container_width=True
            )

            st.success(
                f"Model: {result['model']} | "
                f"Time: {generation_time}s"
            )

# --------------------------------------------------
# IMAGE → VIDEO SCREEN
# --------------------------------------------------
def image_to_video_screen():
    st.button("Back", on_click=go_to, args=("home",))

    st.header("Image → Video")
    st.write("Generate videos from image")

    # Upload original image
    image_file = st.file_uploader(
        "Upload image",
        type=["jpg", "jpeg", "png"],
        help="Upload the image you want to modify"
    )

    if not image_file:
        st.info("Please upload an image to continue.")
        return

    # Get image bytes ONCE
    image_bytes = image_file.getvalue()

    st.image(
        image_file,
        caption="Original Image",
        use_container_width=True
    )

    st.divider()

    prompt = st.text_area("Enter your prompt", height=120)

    # Only needed for free mode (fal.ai)
    image_url = upload_temp_image(image_bytes)

    # MODE SELECTOR
    mode = st.selectbox(
        "Select Generation Mode",
        ["free", "premium", "membership"]
    )

    if st.button("Generate Video"):
        if not prompt.strip():
            st.error("Prompt cannot be empty")
            return

        with st.spinner("Generating video... This may take some time ⏳"):
            try:
                result = image_to_video(
                    image_url=image_url,
                    image_bytes=image_bytes,
                    prompt=prompt,
                    mode=mode
                )

                video_url = result.get("video_url")
                model = result.get("model")

                if not video_url:
                    st.error("No video URL received")
                    return

                st.video(video_url)
                st.success(f"Model: {model}")

            except Exception as e:
                st.error(f"Error generating video: {e}")


# --------------------------------------------------
# ROUTER
# --------------------------------------------------
if st.session_state.page == "home":
    home_screen()

elif st.session_state.page == "text_to_video":
    text_to_video_screen()

elif st.session_state.page == "image_to_video":
    image_to_video_screen()

elif st.session_state.page == "bg_diffusion":
    bg_diffusion_screen()

elif st.session_state.page == "bg_remove":
    bg_remove_screen()

elif st.session_state.page == "upscale":
    upscale_screen()

elif st.session_state.page == "colorize":
    colorize_screen()