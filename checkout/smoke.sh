#!/usr/bin/env bash
# Fast sim checks: health + Activity API/UI (no capture, nft, or network scan).
set -euo pipefail
: "${PORT:?}"
: "${API_PORT:?}"

health="$(curl -fsS "http://127.0.0.1:${API_PORT}/health")"
grep -q '"status":"ok"' <<<"$health"
grep -q 'prototype-sim' <<<"$health"

services="$(curl -fsS "http://127.0.0.1:${API_PORT}/api/services")"
grep -q beaconer <<<"$services"
grep -q dns-tunnel <<<"$services"
grep -q exfil-monitor <<<"$services"

netflow="$(curl -fsS "http://127.0.0.1:${API_PORT}/api/netflow?range=1h")"
grep -q '"range":"1h"' <<<"$netflow"

html="$(curl -fsS "http://127.0.0.1:${PORT}/")"
grep -qi Activity <<<"$html"
grep -qi 'Connection history' <<<"$html"