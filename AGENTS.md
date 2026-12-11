# AGENTS.md — netwatch

Guidance for coding agents working in this repository: a **graham-bell prototype** of a local network watcher (Activity panel, netflow history, block/capture APIs) using **sim data**, not live capture.

**Stack:** Python 3.11+ **FastAPI** + **Pydantic** (`backend/main.py`, `backend/requirements.txt`); **SQLite** is the planned production store (README) but is not wired yet—the backend serves in-memory sim payloads. **Frontend** is static **HTML/JS** with **Tailwind CDN** (`frontend/index.html`), fetching `http://127.0.0.1:8000`. Planned production pieces (Svelte, offline GeoIP, real **tshark**/**nftables**) live in **beads.md**, not in this prototype.

**Posture (ponytail):** netwatch has been in tree since 2026-10-21—keep changes small and faithful to the sim demo. Do not drop **request validation** (Pydantic models on `/api/block` and `/api/capture`), **security** (no secrets in git; prototype must not apply firewall rules or spawn capture), **error handling** on new API paths, or **accessibility** basics on UI changes (`lang="en"`, labels on radios/checkboxes in the block modal).

## Commands

| Purpose | Command |
|--------|---------|
| **Dev — backend** | `cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt && uvicorn main:app --reload --port 8000` |
| **Dev — frontend** | `cd frontend && python -m http.server 8080` then open `http://localhost:8080` (or open `frontend/index.html`; API base is hard-coded to `127.0.0.1:8000`) |
| **Test** | No automated test runner, `pytest` config, or CI test script exists in this tree—do not invent one; use manual checks below. |
| **Lint** | No formatter/linter config (ruff, mypy, eslint, etc.) is checked in—do not claim a repo-wide lint command. |
| **Demo** | Follow [DEMO.md](DEMO.md): run backend + frontend, confirm Activity services and Connection history; optional `curl` samples in DEMO.md for `/api/services`, `/api/netflow?range=1h`, `/api/block`, `/api/capture`. |

## Hard prohibitions

| Never | Instead |
|-------|---------|
| Commit private keys, API tokens, `.env` files, GeoIP license secrets, or PCAPs with sensitive traffic | Keep secrets local; rely on `.gitignore` patterns; document env vars in prose only |
| Set `applied: True` or shell out to **nftables** from `backend/main.py` `/api/block` (prototype returns `applied: False` and a generated rule string only) | Return generated `snarksentinel` inet rules in JSON; leave real apply/audit to beads roadmap item “nft apply with audit” |
| Execute **tshark** (or write pcaps) from `/api/capture` in the prototype (`main.py` documents the command only) | Return `command` / `pcap` / `note` as today; implement privileged capture behind beads “real packet path” + privilege separation |
| Implement **beads.md** production rebuild items (live capture, durable flows, Svelte UI, e2e harness) inside casual prototype edits | Extend sim behavior only when scenarios in `openspec/netwatch.feature` require it; park production work in beads |

## Verify by change type

| Change type | Verify |
|-------------|--------|
| **backend** (`backend/main.py`) | `curl -s http://127.0.0.1:8000/health`; exercise endpoints in DEMO.md; confirm CORS still allows localhost `:8080` if you touch middleware |
| **frontend** (`frontend/index.html`) | With backend on `:8000`, load UI; Activity tab shows **beaconer**, **dns-tunnel**, **exfil-monitor**; block modal posts to `/api/block` and shows returned rule |
| **openspec / feature** (`openspec/netwatch.feature`) | Wording matches what the sim prototype actually does; tag aspirational scenarios as in the file today |
| **docs** (README, DEMO, LEARNINGS, beads) | Claims match code (sim vs live, optional tshark privileges, no external GeoIP calls by default per LEARNINGS) |

## Source of truth

| Topic | Authoritative file |
|-------|-------------------|
| Acceptable user-visible behavior (Gherkin) | `openspec/netwatch.feature` |
| What is prototype vs production roadmap | `beads.md` |
| Runnable demo steps and sample curls | `DEMO.md` |
| GeoIP vs connection attribution, UI/capture tradeoffs | `LEARNINGS.md` |
| Product framing and stack summary | `README.md` |

## House vocabulary

Use terms that already appear in tree docs/code: **netwatch**, **Activity** panel, **netflow**, **services** / **peers** (**active**, **stale**, **disconnected**), **beaconer**, **dns-tunnel**, **exfil-monitor**, **VirusTotal**-style **badge**, **Block IP** / **Block network** (`mode` `ip` \| `network`), **nft** rules on table **`snarksentinel`**, **sim** / **prototype-sim**, **beads**, **graham-bell**. Do not relabel these (e.g. “flows” alone when the UI says “Connection history” and API says `netflow`).

Patterns borrowed: [ossrules.md](https://ossrules.md/) — hard-prohibition, verification-matrix, single-source, house-vocabulary.