---
name: deploy-to-product-environment
description: Deploy an application (built by Cursor, Claude Code, Codex, Trae, CodeBuddy, etc.) to the letoken.cc production stack (HAProxy -> Nginx Proxy Manager -> backend app node). Use whenever the user asks to deploy, release, publish, restart, or expose a service on a letoken.cc subdomain.
---

# Deploy to Production Environment

## 1. Environment

```
Internet -> aws-lightsail-sg (HAProxy) -> oracle frontend-jp (Nginx Proxy Manager) -> oracle backend-jp (apps)
```

| Node | Region | Role | IP | Listening | Firewall |
|---|---|---|---|---|---|
| aws-lightsail-sg | Singapore | HAProxy, TCP passthrough | 3.1.13.144 | 80, 443, 8084 (status page) | Public whitelist IPs only |
| oracle frontend-jp | Japan | Nginx Proxy Manager (NPM) | 161.33.7.150 | 80, 443 (from HAProxy 80, 443) | All ports from HAProxy, plus whitelist IPs |
| oracle backend-jp | Japan | Application node | 217.142.250.112 | Per application | Default: frontend-jp and a few whitelisted IPs only |

- The agent runs on the local dev host and reaches servers over SSH.
- DNS is on Cloudflare. Main domain `letoken.cc`; every business uses a subdomain, e.g. `pgh.letoken.cc`.
- NPM admin: `http://npm-manager.letoken.cc/`. HAProxy status: `http://3.1.13.144:8084/` (read-only).

### Shared services on backend-jp (all Docker)

| Type | Image | Network | Docker host | Admin UI |
|---|---|---|---|---|
| PostgreSQL | postgres:16-alpine | `ai-infra` | `ai-postgres` | http://pgadmin.letoken.cc |
| MySQL | mysql:8.4 | `mysql-net` | `mysql` | http://pma.letoken.cc |
| Redis | redis:7-alpine | `ai-infra` | `ai-redis` | http://redisadmin.letoken.cc |
| MinIO | RELEASE.2025-04-22T22-12-26Z | `ai-infra` | `minio` | https://minio.letoken.cc |

Apps join the matching Docker network and connect by docker host name. Use these services; never add new middleware.

## 2. Hard rules

Stop and ask the user when any of these would be violated.

1. **Docker first.** If Docker cannot be used, tell the user explicitly and STOP until they explicitly agree.
2. **No middleware changes.** Installing, upgrading, or reconfiguring middleware is an architecture change and needs explicit approval.
3. **HAProxy and NPM are untouchable server-side.** Never SSH into aws-lightsail-sg or frontend-jp, and never edit their config, containers, or firewall. Only their HTTP management ports are allowed: HAProxy 8084 is read-only; NPM only via its HTTP admin API to add one Proxy Host (and certificate) for the new subdomain. Never edit or delete existing NPM hosts.
4. **No firewall changes**, including on backend-jp.
5. **Never auto-generate DB/cache credentials.** Ask the user for real, per-app credentials.
6. Do not touch other applications' directories, containers, ports, or databases. Never delete data, volumes, or other proxy hosts without explicit approval.
7. **Secrets never enter the skill, repo, logs, or chat** (see Section 4).

## 3. Procedure

Collect first: app name, subdomain, port, source location, required middleware.

**Step 0 - Preflight (read-only, backend-jp)**: `docker ps`, disk space, port free (`ss -tlnp`), `/app/<app_name>/` absent (if present, it is an update: back up first), Docker usable (else rule 1).

**Step 1 - Deploy on backend-jp**
- Everything under `/app/<app_name>/`, via `docker compose`, `restart: unless-stopped`, attached to `ai-infra` / `mysql-net` only if needed.
- Provide `start.sh`, `stop.sh`, `restart.sh` (or a systemd unit if Docker is not used and the user approved).
- Write `/app/<app_name>/init.txt` (chmod 600) at the end, for operators: what was deployed and when, directory layout, ports, accounts and passwords, DB/cache connection info, start/stop/restart commands, log locations, and the DNS/proxy entries created.
- Verify on the node: `curl -sS -I http://127.0.0.1:<port>/`.

**Step 2 - DNS (Cloudflare)**: `cf-dns-add.sh <subdomain>` creates `A <subdomain>.letoken.cc -> 3.1.13.144`. Follow the existing proxied/DNS-only convention; ask if unclear. DNS goes before the certificate so validation can succeed.

**Step 3 - Proxy host (NPM)**: `npm-add-host.sh <subdomain> 217.142.250.112 <port>` creates the host (scheme `http`, websockets if needed) and requests the certificate. Prefer DNS-01 via Cloudflare, because the public entry is IP-whitelisted and HTTP-01 may be blocked. If issuance fails or frontend-jp cannot reach the app port, report it; do not change firewalls.

**Step 4 - Verify end to end**: `dig +short <sub>.letoken.cc` returns 3.1.13.144; `curl -sS -I https://<sub>.letoken.cc/` gives the expected status; certificate valid; one functional request works. Report: URL, what was created on each node, location of `init.txt`, how to restart.

## 4. Secrets

- Secrets live in `~/.config/deploy-prod/secrets.env` (mode 600, outside any repo): `NPM_API_URL`, `NPM_DEPLOY_USER`, `NPM_DEPLOY_PASSWORD`, `CF_API_TOKEN`, `CF_ZONE_ID`.
- The agent must not read, print, or grep that file or any secret variable. It may only call the wrapper scripts in `~/.config/deploy-prod/bin/`, which load secrets internally and print no secrets:
  - `cf-dns-add.sh <subdomain>`: create-only; refuses names outside `*.letoken.cc`; never edits or deletes.
  - `npm-add-host.sh <subdomain> <backend_ip> <port>`: creates one host; refuses to modify or delete existing hosts.
- Least privilege: the Cloudflare token is scoped to DNS edit on `letoken.cc`; NPM uses a dedicated `deployer` user limited to proxy hosts and certificates.
- MySQL / PostgreSQL / Redis / MinIO credentials are not stored anywhere in this setup. The user supplies a per-app account (never root/admin); it goes only into that app's `.env` and its `init.txt` on backend-jp.
- If a secret was ever pasted into chat or committed, treat it as leaked and ask the user to rotate it.

## 5. When blocked

If a step cannot be completed (no SSH access, wrapper script or credentials missing, Docker impossible, certificate or connectivity failure), stop at that step. State what is blocked and why, what is already done, and the exact manual action the user needs to take. Never work around a block.
