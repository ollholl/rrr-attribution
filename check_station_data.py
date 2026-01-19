#!/usr/bin/env python3
"""Check data availability for a Frost station."""
import os
import sys
from pathlib import Path
import subroutines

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

station = sys.argv[1] if len(sys.argv) > 1 else "SN18810"
month = int(sys.argv[2]) if len(sys.argv) > 2 else 7

print(f"Checking {station} for month {month}...")
try:
    data = subroutines.read_obs_temp_frost(client, station, month)
    print(f"Years of data: {len(data)}")
    if len(data) > 0:
        print(f"First year: {data.index.min()}, Last year: {data.index.max()}")
    else:
        print("No data available")
except Exception as e:
    print(f"Error: {e}")

