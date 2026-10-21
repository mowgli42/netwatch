# netwatch

Local network watcher for visibility into connections, peer status, IP locations, and long-term flow insights.

Inspired by concepts from [Snitch](https://github.com/aixisstudio/Snitch) (offline GeoIP via DB-IP/MaxMind, process attribution, anomaly signals such as beaconing and exfiltration) and the Activity panel + netflow ideas from snarksentinel. Unclear whether Snitch's approach is optimal for *determining connections* (we use socket/process + flow aggregation instead); for *location* we adopt the proven offline database path while leaving room for RTT-vs-geo checks (SNITCH paper style) later.

Built to match the provided mockups: dark Activity dashboard with service cards, peer status dots, VirusTotal-style badges, and netflow-style connection history; plus the Block IP / Block network modal that emits nftables rules.

## Features (MVP / prototype)

- **Activity panel**: Services (e.g. beaconer, dns-tunnel, exfil-monitor) with PID, peer list (active / stale / disconnected), last-seen, and threat badges.
- **Connection history**: Netflow-style view (protocol, remote IP:port, relative time, bytes) for long-term insights.
- **Block actions**: Choose Block IP or Block network (/24), generate and (optionally) apply nftables rule.
- **Offline IP geolocation**: Planned MaxMind GeoLite2 or DB-IP Lite (no external calls by default).
- **Network capture**: Trigger tshark capture on an interface for later analysis.
- Dark UI matching the mockups.

## Stack

- Backend: Python 3.11+ FastAPI + SQLite (sim data in prototype)
- Frontend: Static HTML/JS (dark theme) that renders the panels; Svelte planned for production
- Capture / flows: tshark (Wireshark CLI) + future nfstream or pure aggregation
- Blocking: nftables (Linux)

## Quick start

See [DEMO.md](DEMO.md).

## Status

Graham-bell prototype: working sim demo, OpenSpec + Gherkin, beads roadmap for production rebuild. Not yet a production monitor.

## License

MIT (prototype).
