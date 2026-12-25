
# 1. Python runtime
FROM python:3.10.22-slim-bookworm

# 2. Python environment configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PIP_NO_CACHE_DIR=1

# 3. Application working directory
WORKDIR /app

# 4. Install runtime library required by XGBoost/CatBoost
RUN apt-get update && \
    apt-get install -y --no-install-recommends libgomp1 ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# 5. Copy dependency file first
COPY requirements.txt .

# 6. Install Python dependencies
RUN python -m pip install --upgrade pip && \
    python -m pip install --no-cache-dir -r requirements.txt

# 7. Copy application and required model files
COPY . .

# 8. Default local port
ENV PORT=8000

# 9. Document application port
EXPOSE 8000

# 10. Start FastAPI application
CMD ["sh", "-c", "exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}"]
