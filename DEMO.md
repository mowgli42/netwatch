# DEMO.md — netwatch prototype

Happy-path demo that can be exercised in under two minutes. Uses sim data (no real packet capture or nftables required for the UI walkthrough).

## Prerequisites

- Python 3.11+
- (Optional for real capture) `tshark` / Wireshark installed and CAP_NET_RAW or root

## Run the backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install fastapi uvicorn
uvicorn main:app --reload --port 8000
```

## Open the UI

Open `frontend/index.html` in a browser (or serve it):

```bash
cd frontend
python -m http.server 8080
# then visit http://localhost:8080
```

The page fetches from `http://127.0.0.1:8000` (CORS enabled for localhost).

## What you should see

1. **Activity tab** — three service cards (beaconer, dns-tunnel, exfil-monitor) with colored peer status dots and VirusTotal-style badges.
2. **Connection history** — netflow-style table for the last 1 h (TCP/UDP/ICMP entries with sizes and relative times).
3. Click a peer or use the Block button (if wired) → Block modal for an example IP (`203.0.113.8`) with Block IP vs Block network radio, the generated nft rule, Accept toggle, and Apply.

## Sample API calls (curl)

```bash
curl http://127.0.0.1:8000/api/services
curl http://127.0.0.1:8000/api/netflow?range=1h
curl -X POST http://127.0.0.1:8000/api/block \
  -H 'Content-Type: application/json' \
  -d '{"ip":"203.0.113.8","mode":"ip","accept":true}'
```

## Capture trigger (optional, needs privileges)

```bash
curl -X POST http://127.0.0.1:8000/api/capture \
  -H 'Content-Type: application/json' \
  -d '{"interface":"eth0","duration":30,"filter":"tcp port 443"}'
```

Returns a path to the resulting pcap (or a simulated path in demo mode).

## Screenshots

Mockups provided by the user are the design target. After the first real run, drop screenshots under `docs/demo/`.

## Sample log (successful sim run)

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     GET /api/services 200
INFO:     GET /api/netflow?range=1h 200
INFO:     POST /api/block 200  (rule generated, not applied in sim)
```
