# Multi-stage build for smaller image
FROM docker.io/python:3.12-alpine AS builder

# Install build dependencies
RUN apk add --no-cache gcc musl-dev libffi-dev python3-dev nmap

WORKDIR /usr/src/app

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir --user -r requirements.txt

# Final stage
FROM docker.io/python:3.12-alpine

# Install runtime dependencies
RUN apk add --no-cache nmap bash libffi && \
    apk upgrade --no-cache

# Create non-root user
RUN addgroup -g 1000 socialfish && \
    adduser -D -u 1000 -G socialfish socialfish

WORKDIR /usr/src/app

# Copy Python packages from builder
COPY --from=builder /root/.local /home/socialfish/.local

# Copy application code
COPY --chown=socialfish:socialfish . .

# Create necessary directories
RUN mkdir -p templates/fake && \
    chown -R socialfish:socialfish templates/fake

# Switch to non-root user
USER socialfish

# Set PATH for user-installed packages
ENV PATH=/home/socialfish/.local/bin:$PATH

# Expose port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:5000/neptune', timeout=5)" || exit 1

# Run with gunicorn in production
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--timeout", "120", "--access-logfile", "-", "--error-logfile", "-", "SocialFish:app"]