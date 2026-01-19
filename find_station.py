#!/usr/bin/env python3
"""Find Frost station by name."""
import os
import sys
from pathlib import Path
import requests

def _load_dotenv(dotenv_path):
    if not dotenv_path.exists():
        return
    for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"'))

_load_dotenv(Path(__file__).with_name(".env"))
client = os.environ.get("FROST_CLIENT_ID", "")
if not client:
    print("FROST_CLIENT_ID not set")
    sys.exit(1)

query = sys.argv[1] if len(sys.argv) > 1 else "Ona"
url = "https://frost.met.no/sources/v0.jsonld"
params = {"name": f"{query}*"}
resp = requests.get(url, params=params, auth=(client, ""))
data = resp.json()
for s in data.get("data", []):
    print(s["id"], "-", s.get("shortName", s.get("name", "N/A")))

