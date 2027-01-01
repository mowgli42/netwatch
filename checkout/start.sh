#!/usr/bin/env bash
# Start netwatch sim backend + static UI on assigned checkout ports.
set -euo pipefail
: "${CHECKOUT_ARTIFACTS:?}"
: "${PORT:?}"
: "${API_PORT:?}"
: "${LOOP_ROOT:?}"

# shellcheck source=/dev/null
source "${LOOP_ROOT}/scripts/checkout/_lib.sh"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$CHECKOUT_ARTIFACTS"
: >"${CHECKOUT_ARTIFACTS}/pids.txt"

if [[ ! -d "$ROOT/backend/.venv" ]]; then
  python3 -m venv "$ROOT/backend/.venv"
fi
# shellcheck disable=SC1091
source "$ROOT/backend/.venv/bin/activate"
pip -q install -r "$ROOT/backend/requirements.txt"

export NETWATCH_EXTRA_CORS_ORIGINS="http://127.0.0.1:${PORT}"

(
  cd "$ROOT/backend"
  exec uvicorn main:app --host 127.0.0.1 --port "$API_PORT"
) &
echo $! >>"${CHECKOUT_ARTIFACTS}/pids.txt"
wait_for_port "$API_PORT" 30

WWW="$CHECKOUT_ARTIFACTS/www"
rm -rf "$WWW"
mkdir -p "$WWW"
cp "$ROOT/frontend/index.html" "$WWW/index.html"
sed -i "s|http://127.0.0.1:8000|http://127.0.0.1:${API_PORT}|g" "$WWW/index.html"

(
  cd "$WWW"
  exec python3 -m http.server "$PORT" --bind 127.0.0.1
) &
echo $! >>"${CHECKOUT_ARTIFACTS}/pids.txt"
wait_for_port "$PORT" 30