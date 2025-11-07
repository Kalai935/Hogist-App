# ============================================
# ✅ Dockerfile for FastAPI + Celery + Gemini Caption Generator
# ============================================

# Use a lightweight official Python image
FROM python:3.11-slim-bookworm

# Prevent Python from buffering stdout/stderr
ENV PYTHONUNBUFFERED=1

# Define the working directory
WORKDIR /app

# Install required system libraries for OpenCV, ffmpeg, and image handling
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    libsm6 \
    libxext6 \
    libxrender1 \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency file first (better layer caching)
COPY requirements.txt .

# Upgrade pip and install dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Expose the FastAPI port
EXPOSE 8000

# Start the FastAPI app using Uvicorn
# '--host 0.0.0.0' allows access from outside the container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]