# MeshEye integration — OBSERVE candidate

## Evidence, 2026-12-02
- Upstream: https://github.com/malinchevart/MeshEye, release v3.9.8, source commit 9871073fff64b2e941dfed04b1925cdf807b975a, GPL-3.0-only. Keep independent service; no upstream code copied into this adapter.
- Source checked out on a Linux test host. Node 26/npm 11 available.
- npm ci failed EUSAGE: upstream lockfile omitted optional BLE/DBus dependency entries (including @stoprocent/noble@2.8.0 and dbus-next@0.10.2). Dependency recovery held at operator approval. Upstream integration suite NOT RUN.
- Adapter and nine mock HTTP tests checked out from GitHub at 11ef16eff31c7a55b452667c1e4bcf9e8905763d; python -m unittest -v test_mesh_observe: 9 passed (3.532s), exit 0. This is simulation, NOT physical RF proof.
- Initial serial scan found no attached USB serial radio. Physical compatibility UNKNOWN.

## Boundary
MeshEye owns radio transport and raw packet storage. Fleet owns orchestration, authority and jobs. This candidate is a standalone stdio MCP adapter using the official Python MCP SDK and a fixed loopback GET allowlist. It does not send messages, configure radios, scan, restart services or change firmware. No public endpoint or automatic network action is required. Nodes and packets have explicit field allowlists. Network-health results and node IDs remain private operational data. Do not send them to public repositories or unapproved services.

## Acceptance sequence
1. Approve scoped dependency recovery through Fleet. Inspect resolved dependency versions and integrity; generate a reviewed lockfile in an isolated build before production. Run upstream test suite in a clean temporary data directory, no physical radios.
2. Start the pinned upstream server as a non-root local service with HOST=127.0.0.1, PORT=18081 and a dedicated private DATA_DIR (mode 0700). Configure autoConnect off, MQTT disabled and autoPing disabled. Verify actual bind address, settings, and no radio connections. Configure upstream administrator authentication before any shared-host access. Do not expose upstream admin routes on a public interface.
3. Generate a read-only API token through upstream settings. Store only in a local 0600 token file; never print, commit or put token in URLs. Confirm unauthorized requests fail and GET API succeeds.
4. Use a dedicated venv with a reviewed, pinned Python MCP SDK; set MESHEYE_PORT and MESHEYE_TOKEN_FILE; run python mesh_observe.py as a local stdio MCP server. Verify initialize, tools/list, six tools/call operations and denied mutation. Mock tests run with stdlib alone: python -m unittest -v test_mesh_observe.
5. Register the adapter with the existing authoritative Fleet/SENTIENCE client only after verifying the MCP handshake. No duplicate scheduler. Keep the initial authority OBSERVE.
6. Connect a known radio with operator authorization; verify protocol identity, regional configuration and real incoming telemetry using separate evidence. Configure appropriate Australian radio parameters before any intentional RF transmission.
7. Add topology/RF coverage, MQTT, Reticulum and explicit APPROVAL/PHYSICAL control adapters as separate reviewed work. No transmit tool until hardware and regulatory acceptance. No unattended writes.

## Status
Source, code and mock tests verified; upstream install, service deployment, SDK handshake, Fleet/SENTIENCE registration and physical radio tests BLOCKED or NOT RUN. No claim of production readiness.
