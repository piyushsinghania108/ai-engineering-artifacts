# Production RAG Service Dockerfile
# ===================================
# Multi-stage build for minimal production image
#
# Build:  docker build -t rag-service:latest .
# Run:    docker run -p 8000:8000 --env-file .env rag-service:latest

# ---------------------------------------------------------------------------
# Stage 1: Dependencies
# ---------------------------------------------------------------------------
FROM python:3.14-slim AS dependencies

WORKDIR /app

# Install system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        build-essential \
        libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ---------------------------------------------------------------------------
# Stage 2: Production
# ---------------------------------------------------------------------------
FROM python:3.14-slim AS production

WORKDIR /app

# Install only runtime system dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        libpq5 \
        curl \
    && rm -rf /var/lib/apt/lists/*

# Copy installed Python packages from dependencies stage
COPY --from=dependencies /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=dependencies /usr/local/bin /usr/local/bin

# Copy application code
COPY main.py .
COPY prompts/ ./prompts/  # Prompt contracts (if externalized)

# Create non-root user
RUN groupadd -r raguser && \
    useradd -r -g raguser -d /app -s /sbin/nologin raguser && \
    chown -R raguser:raguser /app

USER raguser

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Expose port
EXPOSE 8000

# Environment variables (defaults — override with .env or K8s configmap)
ENV LOG_LEVEL=INFO \
    ENABLE_TRACING=true \
    MAX_TOKENS=4096 \
    FAITHFULNESS_THRESHOLD=0.85 \
    CONFIDENCE_THRESHOLD=0.30 \
    MAX_RETRIEVAL_DOCS=10 \
    CACHE_TTL_SECONDS=300 \
    PYTHONUNBUFFERED=1

# Run with uvicorn
CMD ["uvicorn", "main:app", \
     "--host", "0.0.0.0", \
     "--port", "8000", \
     "--workers", "4", \
     "--log-level", "info", \
     "--access-log", \
     "--proxy-headers", \
     "--forwarded-allow-ips", "*"]
