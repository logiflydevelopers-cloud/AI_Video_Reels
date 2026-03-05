FROM python:3.10-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (IMPORTANT: curl + ca-certificates)
RUN apt-get update && apt-get install -y \
    curl \
    ca-certificates \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# --------------------------------------------------
# PRE-DOWNLOAD rembg u2net model (CRITICAL)
# --------------------------------------------------
RUN mkdir -p /root/.u2net && \
    curl -L \
    https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx \
    -o /root/.u2net/u2net.onnx

# App
COPY . .

CMD ["python", "handler.py"]
