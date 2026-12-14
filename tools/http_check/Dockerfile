# syntax=docker/dockerfile:1
# Stage 1 "test": a failing test stops the build here.
FROM python:3.12-slim AS test
WORKDIR /app
COPY http_check.py test_http_check.py ./
RUN python -m unittest -v

# Stage 2 "runtime": only the script, run as a non-root user.
FROM python:3.12-slim
RUN useradd --create-home app
WORKDIR /app
COPY --from=test /app/http_check.py .
USER app
ENTRYPOINT ["python", "http_check.py"]
