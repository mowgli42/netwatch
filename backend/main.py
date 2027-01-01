"""netwatch prototype backend — FastAPI with sim data.

Serves the Activity panel, netflow history, and block/capture endpoints
so the static frontend can demonstrate the mockups without live capture.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import datetime as dt
import os

app = FastAPI(title="netwatch", version="0.1.0-prototype")

_DEFAULT_CORS_ORIGINS = [
    "http://localhost:8080",
    "http://127.0.0.1:8080",
    "http://localhost:5173",
]


def _cors_origins() -> list[str]:
    origins = list(_DEFAULT_CORS_ORIGINS)
    extra = os.environ.get("NETWATCH_EXTRA_CORS_ORIGINS", "").strip()
    if not extra:
        return origins
    for item in extra.split(","):
        origin = item.strip()
        if origin and origin not in origins:
            origins.append(origin)
    return origins


app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Sim data matching the Activity mockup ---

SERVICES = [
    {
        "name": "beaconer",
        "pid": 1847,
        "status": "active",
        "badge": "VirusTotal",
        "peers": [
            {"ip": "10.0.0.5", "status": "active", "last_seen": "12s ago"},
            {"ip": "10.0.0.8", "status": "stale", "last_seen": "4m ago"},
            {"ip": "10.0.0.3", "status": "disconnected", "last_seen": "18m ago"},
        ],
    },
    {
        "name": "dns-tunnel",
        "pid": 2019,
        "status": "active",
        "badge": "VirusTotal",
        "peers": [
            {"ip": "10.0.0.12", "status": "active", "last_seen": "8s ago"},
            {"ip": "10.0.0.17", "status": "stale", "last_seen": "7m ago"},
            {"ip": "10.0.0.21", "status": "disconnected", "last_seen": "32m ago"},
        ],
    },
    {
        "name": "exfil-monitor",
        "pid": 2291,
        "status": "active",
        "badge": "VirusTotal",
        "peers": [
            {"ip": "10.0.0.7", "status": "active", "last_seen": "15s ago"},
            {"ip": "10.0.0.9", "status": "stale", "last_seen": "9m ago"},
            {"ip": "10.0.0.2", "status": "disconnected", "last_seen": "1h ago"},
        ],
    },
]

NETFLOW = [
    {"window": "10:12 – 10:24", "duration": "12m", "flows": [
        {"proto": "TCP", "remote": "10.0.0.5:443", "ago": "12s ago", "size": "1.2 KB"},
        {"proto": "UDP", "remote": "10.0.0.8:53", "ago": "25s ago", "size": "368 B"},
        {"proto": "TCP", "remote": "10.0.0.12:443", "ago": "38s ago", "size": "2.1 KB"},
        {"proto": "ICMP", "remote": "10.0.0.3", "ago": "55s ago", "size": "112 B"},
    ]},
    {"window": "09:42 – 09:58", "duration": "16m", "flows": [
        {"proto": "UDP", "remote": "10.0.0.17:53", "ago": "3m ago", "size": "1.6 KB"},
        {"proto": "TCP", "remote": "10.0.0.21:80", "ago": "5m ago", "size": "812 B"},
        {"proto": "TCP", "remote": "10.0.0.7:443", "ago": "6m ago", "size": "3.4 KB"},
    ]},
    {"window": "09:00 – 09:30", "duration": "30m", "flows": [
        {"proto": "ICMP", "remote": "10.0.0.9", "ago": "9m ago", "size": "96 B"},
        {"proto": "UDP", "remote": "10.0.0.2:53", "ago": "12m ago", "size": "512 B"},
        {"proto": "TCP", "remote": "10.0.0.5:443", "ago": "15m ago", "size": "1.8 KB"},
    ]},
]


class BlockRequest(BaseModel):
    ip: str
    mode: str = "ip"  # "ip" or "network"
    accept: bool = True


class CaptureRequest(BaseModel):
    interface: str = "eth0"
    duration: int = 30
    filter: Optional[str] = None


@app.get("/api/services")
def get_services():
    return {"services": SERVICES}


@app.get("/api/netflow")
def get_netflow(range: str = "1h"):
    return {"range": range, "windows": NETFLOW, "note": "Showing netflow for last 1h (sim)"}


@app.post("/api/block")
def block(req: BlockRequest):
    if req.mode == "network":
        # crude /24
        parts = req.ip.split(".")
        net = ".".join(parts[:3]) + ".0/24"
        rule = f"add rule inet snarksentinel input ip saddr {net} drop"
    else:
        rule = f"add rule inet snarksentinel input ip saddr {req.ip}/32 drop"
    return {
        "ip": req.ip,
        "mode": req.mode,
        "rule": rule,
        "applied": False,  # prototype never applies
        "message": "Rule generated (sim). Accept toggle respected but not applied.",
    }


@app.post("/api/capture")
def capture(req: CaptureRequest):
    # Prototype: do not actually run tshark. Document the command.
    cmd = f"tshark -i {req.interface} -a duration:{req.duration}"
    if req.filter:
        cmd += f" -f '{req.filter}'"
    cmd += " -w /tmp/netwatch-capture.pcap"
    return {
        "command": cmd,
        "pcap": "/tmp/netwatch-capture.pcap",
        "note": "Prototype returns the command only. Real implementation would exec with privileges.",
    }


@app.get("/health")
def health():
    return {"status": "ok", "mode": "prototype-sim"}
