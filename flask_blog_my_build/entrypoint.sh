#!/bin/sh
set -e

echo "Running database migrations..."
flask db upgrade

echo "Starting server..."
exec gunicorn \
  --bind 0.0.0.0:5000 \
  --workers 2 \
  --access-logfile - \
  wsgi:app
