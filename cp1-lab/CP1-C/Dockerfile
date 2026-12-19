# Stage 1: Prepare / stage application artifacts
FROM python:3.12-slim AS builder

WORKDIR /build
COPY top_senders.py mbox-short.txt ./

# Stage 2: Minimal runtime stage as a non-root user
FROM python:3.12-slim AS runtime

RUN useradd --uid 10001 --create-home --shell /usr/sbin/nologin appuser

WORKDIR /app
COPY --from=builder --chown=appuser:appuser /build/top_senders.py /build/mbox-short.txt ./

USER appuser

CMD ["python", "top_senders.py", "mbox-short.txt"]

#cd ~/cp1-lab
#docker build -t cp1b-senders:nonroot .
#docker run --rm cp1b-senders:nonroot
#docker run --rm --entrypoint id cp1b-senders:nonroot -u
