# Beads — Production Rebuild Roadmap

These are the honest items required to turn the graham-bell prototype into something that can survive real traffic, real privileges, and real maintainability. Do not implement them inside the prototype.

## Capture & flows

1. **Replace sim data with live capture**  
   Use `tshark -T ek` or nfstream / libpcap bindings. Handle privilege dropping after capture start. Bead: "real packet path".

2. **Durable netflow aggregation**  
   SQLite or ClickHouse for long-term flow storage (5-tuple, bytes, packets, first/last, app). Retention policy, rollups for Day/Week. Bead: "durable flows".

3. **Process / service attribution**  
   Map sockets to PIDs (Linux: `/proc/net/tcp` + `/proc/<pid>/fd`, or eBPF). Distinguish user services from system. Bead: "process attribution".

## Geolocation & intelligence

4. **Ship offline GeoIP**  
   Bundle or download (with consent) MaxMind GeoLite2-City + ASN or DB-IP Lite. Local lookup only. Bead: "offline geo".

5. **Optional RTT-vs-geo VPN signal**  
   Measure handshake RTT and compare to landmark distance (SNITCH-paper idea). Bead: "rtt geo consistency".

6. **Threat intel badges**  
   Local VirusTotal-style cache or AbuseIPDB equivalent; never block the UI on external calls. Bead: "local threat cache".

## Blocking

7. **Safe nftables application**  
   Dry-run, confirmation, audit log, easy rollback. Support both host and router modes. Bead: "nft apply with audit".

8. **Rule persistence and UI management**  
   Store active blocks, show them, allow remove. Bead: "block management".

## UI & deploy

9. **Svelte frontend**  
   Replace static HTML with Svelte + Tailwind matching the mockups exactly. WebSocket for live updates. Bead: "svelte ui".

10. **Vercel / static demo + local container**  
    Public static demo of the UI with fixtures; Docker Compose for local privileged capture. Bead: "deploy surfaces".

11. **Observability**  
    Structured logs, metrics on capture drop rate, flow count. Bead: "observability".

## Testing & hardening

12. **E2E with fixtures**  
    Playwright or equivalent against the Svelte app using recorded netflow JSON. Bead: "e2e harness".

13. **Privilege model**  
    Capture runs as root/cap_net_raw, API as unprivileged user; communicate via Unix socket or authenticated local channel. Bead: "privilege separation".
