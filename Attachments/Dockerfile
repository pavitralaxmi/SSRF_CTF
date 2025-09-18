# Use Python base image
FROM python:3.10-slim

# Set work directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app
COPY . .

# Default env var (Render will override with its dashboard)
ENV CTF_FLAG="flag{ssrf-universal-2025}"

# Expose port
EXPOSE 5000

# Run the app
CMD ["python", "app.py"]
