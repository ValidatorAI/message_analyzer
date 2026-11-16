#!/usr/bin/env python3
"""Streamable-HTTP MCP JSON-RPC client for direct-drive recovery when the deferred
tool catalog is missing a configured mcp_servers entry.

Usage:
  python3 mcp_http_client.py <url> <bearer_key> list
  python3 mcp_http_client.py <url> <bearer_key> <tool_name> <argsfile.json or ->

Get <url> and the env-var NAME from the active profile's config.yaml mcp_servers
section, and the key VALUE from that profile's .env. Print output to a file or
pipe through json parsing; keep every call a one-line terminal invocation (no
heredocs unattended - a flagged heredoc with no approver BLOCKS on timeout).
"""
import json
import re
import sys
import urllib.request


def env_key(path, name):
    """Pull one var from a KEY=VALUE .env file."""
    for line in open(path):
        m = re.match(r"^(?:export\s+)?([A-Z_0-9]+)=(.*)$", line.strip())
        if m and m.group(1) == name:
            return m.group(2).strip('"').strip("'")
    raise SystemExit("key %s not found in %s" % (name, path))


def _post(url, key, payload, session_id=None):
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Authorization": "Bearer " + key,
    }
    if session_id:
        headers["mcp-session-id"] = session_id
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), headers=headers, method="POST"
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        sid = resp.headers.get("mcp-session-id")
        body = resp.read().decode()
    out = None
    for line in body.splitlines():
        if line.startswith("data:"):
            out = json.loads(line[5:].strip())
    if out is None and body.strip().startswith("{"):
        out = json.loads(body.strip())
    return sid, out


class Client:
    def __init__(self, url, key):
        self.url, self.key = url, key
        sid, _ = _post(
            url, key,
            {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
                "protocolVersion": "2024-11-05", "capabilities": {},
                "clientInfo": {"name": "analyzer", "version": "1"}}})
        self.sid = sid
        _post(url, key,
              {"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}}, sid)

    def call(self, tool, arguments):
        _, resp = _post(self.url, self.key,
                        {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                         "params": {"name": tool, "arguments": arguments}}, self.sid)
        if resp is None:
            return {"error": "empty response"}
        if "error" in resp:
            return {"error": resp["error"]}
        texts = [c.get("text", "") for c in resp.get("result", {}).get("content", [])
                 if c.get("type") == "text"]
        joined = "\n".join(texts)
        try:
            return json.loads(joined)
        except Exception:
            return {"raw": joined}

    def schema(self, tool_name):
        _, resp = _post(self.url, self.key,
                        {"jsonrpc": "2.0", "id": 3, "method": "tools/list", "params": {}},
                        self.sid)
        for t in resp.get("result", {}).get("tools", []):
            if t["name"] == tool_name:
                return t.get("inputSchema", {})
        return {"error": "tool not found"}

    def tools(self):
        _, resp = _post(self.url, self.key,
                        {"jsonrpc": "2.0", "id": 3, "method": "tools/list", "params": {}},
                        self.sid)
        return [t["name"] for t in resp.get("result", {}).get("tools", [])]


if __name__ == "__main__":
    url, key, cmd = sys.argv[1], sys.argv[2], sys.argv[3]
    c = Client(url, key)
    if cmd == "list":
        print(json.dumps(c.tools()))
    elif cmd == "schema":
        print(json.dumps(c.schema(sys.argv[4])))
    else:
        args = json.load(open(sys.argv[4])) if sys.argv[4] != "-" else {}
        print(json.dumps(c.call(cmd, args), ensure_ascii=False))
