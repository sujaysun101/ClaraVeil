FROM python:3.13-slim AS builder
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app
COPY --from=builder /install /usr/local
COPY tools ./tools
COPY scripts ./scripts
COPY migrations ./migrations
USER appuser
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python -c "import tools.rate_limit" || exit 1
CMD ["python", "-m", "scripts.check_fixtures"]
