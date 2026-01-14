# ============================================================
# File: Dockerfile
# ============================================================

# Use Python 3.11 slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first (for Docker cache)
COPY app/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app .

# Create data directories
RUN mkdir -p data/raw data/processed data/exports database

# Set Python to run in unbuffered mode (better for logs)
ENV PYTHONUNBUFFERED=1

# Default command (can be overridden)
CMD ["python", "run_pipeline.py"]
# CMD ["tail", "-f", "/dev/null"]
# CMD ["python"]