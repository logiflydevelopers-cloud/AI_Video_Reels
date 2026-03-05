FROM pytorch/pytorch:2.1.2-cuda11.8-cudnn8-runtime

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# -------------------------
# System dependencies (FIXED)
# -------------------------
RUN rm -rf /var/lib/apt/lists/* && \
    apt-get clean && \
    apt-get update --fix-missing && \
    apt-get install -y --no-install-recommends \
        curl \
        ca-certificates \
        libgl1 \
        libglib2.0-0 && \
    rm -rf /var/lib/apt/lists/*

# -------------------------
# Python deps (NO TORCH)
# -------------------------
COPY requirements.txt .
RUN pip install --no-cache-dir \
    runpod \
    numpy==1.26.4 \
    Pillow \
    opencv-python-headless \
    basicsr==1.4.2 \
    realesrgan==0.3.0

# -------------------------
# Model
# -------------------------
RUN mkdir -p /models && \
    curl -L \
    https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGAN_x4plus.pth \
    -o /models/RealESRGAN_x4plus.pth

COPY . .

CMD ["python", "handler.py"]
