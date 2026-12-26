FROM mcr.microsoft.com/devcontainers/python:3.14-bookworm@sha256:6ed8a83ed447d20613b2a7160c710f70426c41f904da9a6c3a546c4c9f30f303

RUN pip install --no-cache-dir \
        pip==26.3.1 \
        setuptools==84.2.1 \
        wheel==0.48.0

COPY backend/requirements.txt backend/requirements-dev.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements-dev.txt \
    && rm /tmp/requirements.txt /tmp/requirements-dev.txt
