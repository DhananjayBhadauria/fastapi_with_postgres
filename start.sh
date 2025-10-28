#!/usr/bin/env bash
set -euo pipefail

# Wait for DATABASE_URL to be available (simple loop)
if [ -z "${DATABASE_URL:-}" ]; then
  echo "DATABASE_URL not set. Exiting."
  exit 1
fi

# Optional: wait for Postgres to accept connections (simple retry)
echo "Waiting for database..."
max_retries=20
i=0
while ! python - <<PY
import sys, os, psycopg2
try:
    conn = psycopg2.connect(os.environ["DATABASE_URL"])
    conn.close()
except Exception as e:
    sys.exit(1)
sys.exit(0)
PY
do
  i=$((i+1))
  if [ $i -ge $max_retries ]; then
    echo "Timed out waiting for DB"
    exit 1
  fi
  sleep 2
done
echo "Database available."

# Run aerich migrations (upgrade)
echo "Running aerich upgrade..."
aerich upgrade

# Start uvicorn
echo "Starting uvicorn..."
exec uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000} --workers 1
