# Use Python 3.11 as base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy all application files
COPY . .

# Expose port for Streamlit
EXPOSE 8501

# Default command (can be overridden in docker-compose.yml)
CMD ["python", "run_pipeline.py"]
