FROM postgres:19-bookworm@sha256:4883da92f5782327992f60b6ce96c4f20040c73bad8486cf8c40f9ed4c0b578b

ARG APP_VERSION=0.0.0
LABEL org.opencontainers.image.source="https://github.com/yutinglia/setlist" \
      org.opencontainers.image.version="${APP_VERSION}" \
      org.opencontainers.image.licenses="PostgreSQL"

# Compose uses a named volume whose ownership is initialized from the image.
# Running directly as postgres makes the setuid helper unnecessary and removes
# its separately compiled Go runtime from the production attack surface.
RUN rm -f /usr/local/bin/gosu
USER postgres
