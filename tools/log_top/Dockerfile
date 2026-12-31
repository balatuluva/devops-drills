# syntax=docker/dockerfile:1
# Stage 1 "test": runs the unit tests. A failing test stops the build here.
# Use the base tag you pinned in ADR-005.
FROM python:3.12-slim AS test
WORKDIR /app
RUN pip install --no-cache-dir pytest
# TODO: COPY log_top.py and test_log_top.py into /app
COPY log_top.py test_log_top.py ./
# TODO: RUN the tests: python -m unittest -v
RUN pytest -v

# Stage 2 "runtime": only the script, run as a non-root user. Same tag as stage 1.
FROM python:3.12-slim
# TODO: RUN useradd to create a system user called app
RUN useradd --system app
WORKDIR /app
# TODO: COPY --from=test only /app/log_top.py
COPY --from=test /app/log_top.py ./
# TODO: USER app
USER app
ENTRYPOINT ["python", "log_top.py"]
