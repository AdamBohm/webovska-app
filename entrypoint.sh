#!/bin/bash
# Ensure instance directory exists and is writable by the runtime user
set -e
mkdir -p /app/instance
# If a numeric user is provided via environment, use it; otherwise use 1000
: ${APP_UID:=1000}
: ${APP_GID:=1000}
chown -R "$APP_UID":"$APP_GID" /app/instance || true
exec "$@"
