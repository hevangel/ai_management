#!/usr/bin/env python3
"""Bright Data Web Scraper API helper (custom.brightdata connector).

Credential: surrogate via dynamic_credentials; real key swapped in by authd
only on approved requests to api.brightdata.com. Never prints the key.

Usage:
  brightdata.py status
  brightdata.py scrape <dataset_id> <params_json> <body_json_file>
      POST /datasets/v3/scrape?dataset_id=...&<params>
  brightdata.py trigger <dataset_id> <params_json> <body_json_file>
      POST /datasets/v3/trigger?dataset_id=...&<params>
  brightdata.py progress <snapshot_id>
  brightdata.py snapshot <snapshot_id>
"""
import json
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

BASE = "https://api.brightdata.com"
CONNECTOR = "custom.brightdata"
HOSTS = ["api.brightdata.com"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def call(method, path, params=None, body=None, timeout=300):
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, CONNECTOR, allowed_hosts=HOSTS)
    opener = urllib.request.build_opener(NoRedirect())
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, read_json_response(resp)
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try:
            return e.code, json.loads(raw)
        except json.JSONDecodeError:
            return e.code, {"raw": raw[:2000]}


def main(argv):
    cmd = argv[1]
    if cmd == "status":
        status, out = call("GET", "/status", timeout=30)
    elif cmd in ("scrape", "trigger"):
        dataset_id = argv[2]
        params = json.loads(argv[3]) if len(argv) > 3 else {}
        params["dataset_id"] = dataset_id
        with open(argv[4]) as f:
            body = json.load(f)
        status, out = call("POST", f"/datasets/v3/{cmd}", params=params, body=body)
    elif cmd == "progress":
        status, out = call("GET", f"/datasets/v3/progress/{argv[2]}", timeout=30)
    elif cmd == "snapshot":
        status, out = call(
            "GET", f"/datasets/v3/snapshot/{argv[2]}", params={"format": "json"}
        )
    else:
        print(__doc__)
        return 2
    print(json.dumps({"http_status": status, "response": out}, indent=1)[:200000])
    return 0 if status < 400 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
