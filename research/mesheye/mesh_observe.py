"""Independent MeshEye OBSERVE client. No radio mutation or upstream code vendored."""
import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

ROUTES = {"mesh_health_check":"health", "mesh_radios_list":"radios",
          "mesh_nodes_discover":"nodes", "mesh_packets_observe":"packets",
          "mesh_network_health":"health/net", "mesh_alarms_list":"alarms"}
MAX_BYTES = 4 * 1024 * 1024

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("redirect refused")

def select(obj, fields):
    return {k: obj[k] for k in fields if k in obj}

def observe(name, since=0, limit=100):
    if name not in ROUTES:
        raise ValueError("unauthorized operation")
    if type(since) is not int or since < 0 or type(limit) is not int or not 1 <= limit <= 200:
        raise ValueError("invalid cursor or limit")
    port = int(os.environ.get("MESHEYE_PORT", "18081"))
    if not 1 <= port <= 65535:
        raise ValueError("invalid port")
    headers = {"Accept": "application/json"}
    route = ROUTES[name]
    if route != "health":
        token_path = os.environ.get("MESHEYE_TOKEN_FILE")
        if not token_path:
            raise ValueError("read-only token file required")
        path = Path(token_path)
        if path.stat().st_mode & 0o077:
            raise ValueError("token file permissions must be private")
        token = path.read_text().strip()
        if not token or len(token) > 256 or any(c.isspace() for c in token):
            raise ValueError("invalid token")
        headers["Authorization"] = "Bearer " + token
    url = f"http://127.0.0.1:{port}/api/v1/{route}"
    if route == "packets":
        url += "?" + urlencode({"since": since, "limit": limit})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(urllib.request.Request(url, headers=headers, method="GET"), timeout=5) as res:
        raw = res.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("response too large")
    payload = json.loads(raw)
    if route == "packets":
        payload = {"packets":[select(p, ("rowid","ts","src","port","hops","snr","rssi","noise","size","type","via_mqtt")) for p in payload["packets"]],
                   "next_since":payload["next_since"]}
    elif route == "nodes":
        payload = [select(n, ("id","net","role","hw","online","lastHeard","snr","rssi","noise","reserve","hops","batt","volt","isMe")) for n in payload]
    elif route == "radios":
        payload = [select(r, ("id","kind","state","ready")) for r in payload]
    elif route == "health":
        payload = select(payload, ("ok","app","version","api"))
    elif route == "alarms":
        payload = {"count":len(payload), "levels":[a.get("level") for a in payload]}
    # Network health is upstream aggregate; keep within authorized private context.
    return {"classification":"OBSERVATION", "source":"mesheye-api-v1",
            "observed_at":datetime.now(timezone.utc).isoformat(),
            "physical_verification":"UNKNOWN", "data":payload}

def safe_observe(name, since=0, limit=100):
    try:
        return observe(name, since, limit)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return {"classification":"UNKNOWN", "source":"mesheye-api-v1", "error_type":type(e).__name__}

def main():
    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("FR3K Mesh Intelligence OBSERVE")

    @mcp.tool()
    def mesh_health_check() -> dict:
        """Check API reachability, not RF verification."""
        return safe_observe("mesh_health_check")

    @mcp.tool()
    def mesh_radios_list() -> dict:
        """Read reported radio connection states."""
        return safe_observe("mesh_radios_list")

    @mcp.tool()
    def mesh_nodes_discover() -> dict:
        """Read already observed nodes; no active scan or RF transmission."""
        return safe_observe("mesh_nodes_discover")

    @mcp.tool()
    def mesh_packets_observe(since: int = 0, limit: int = 100) -> dict:
        """Read bounded packet metadata using the upstream row cursor."""
        return safe_observe("mesh_packets_observe", since, limit)

    @mcp.tool()
    def mesh_network_health() -> dict:
        """Read network health; private network context only."""
        return safe_observe("mesh_network_health")

    @mcp.tool()
    def mesh_alarms_list() -> dict:
        """Read alarm count and severity without message bodies."""
        return safe_observe("mesh_alarms_list")

    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
