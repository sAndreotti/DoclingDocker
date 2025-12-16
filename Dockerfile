FROM python:3.10-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    OMP_NUM_THREADS=4 \
    DEBIAN_FRONTEND=noninteractive

# Install system dependencies
# libgl1-mesa-glx and libglib2.0-0 are often needed for cv2/image processing
# poppler-utils for PDF processing
# tesseract-ocr for OCR capabilities
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    poppler-utils \
    tesseract-ocr \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Install Python dependencies
# We install directly to keep it simple, but requirements.txt is also good practice.
# Adding standard scientific libs that might be needed by docling implicitly if not strictly pinned.
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir \
    docling \
    fastapi \
    python-multipart \
    uvicorn

# Copy application code
COPY main.py .

# Expose port
EXPOSE 8000

# Start command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
