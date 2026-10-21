# LEARNINGS.md

## IP location approach

Snitch uses offline GeoIP databases (DB-IP Lite bundled, MaxMind GeoLite2 optional). This is the right default for a privacy-first local watcher: no external calls, city-level accuracy is good enough for the Activity panel.

Whether it is "better for determining connections" is a separate question. Connections are determined by packet capture + socket-to-process mapping, not by geolocation. Geolocation only answers "where is this peer?". We keep them distinct.

Alternative considered: active RTT-vs-landmark measurement (SNITCH paper). Useful as a VPN/proxy signal on top of geo, but not required for the first MVP and adds complexity + external probes. Captured as a bead.

## UI

Static HTML + Tailwind CDN gets the mockup visual in front of the user immediately. Svelte is the intended production path (matches user preference) but would have delayed the first demonstrable panel.

## Capture

tshark is the pragmatic choice for "further analysis" because it is already installed on many systems and can emit JSON or pcap. Prototype only returns the command; real path needs privilege separation.
