FROM pytorch/pytorch:2.1.2-cuda11.8-cudnn8-runtime

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# -------------------------
# System dependencies
# -------------------------
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    ca-certificates \
    libgl1 \
    libglib2.0-0 \
    git \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# -------------------------
# Python dependencies
# -------------------------
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# -------------------------
# DeOldify model (MANDATORY PATH)
# -------------------------
RUN mkdir -p /app/models && \
    curl -L \
    https://huggingface.co/spensercai/DeOldify/resolve/main/ColorizeStable_gen.pth \
    -o /app/models/ColorizeStable_gen.pth

# -------------------------
# App code
# -------------------------
COPY . .

CMD ["python", "handler.py"]
