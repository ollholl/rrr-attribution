# %%
import os
from pathlib import Path

import subroutines

# %%
def _load_dotenv(dotenv_path: Path) -> None:
    if not dotenv_path.exists():
        return

    for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


# %%
metnosid = "SN18700"  # Oslo-Blindern
_load_dotenv(Path(__file__).with_name(".env"))
frost_client_id = os.environ.get("FROST_CLIENT_ID", "").strip()
if not frost_client_id:
    raise RuntimeError("Set FROST_CLIENT_ID in .env or the environment before running this demo.")

# %%
data = subroutines.read_monthly_temps_from_frost(metnosid, frost_client_id, homogenised=True)
# %%
target_mon = 9
data_sel_month = subroutines.read_obs_temp_frost(frost_client_id, metnosid, target_mon)

# %%
print(subroutines.get_station_metadata_frost(metnosid, frost_client_id))

# %%
obs_temp = subroutines.read_obs_temp_frost(frost_client_id, metnosid, target_mon).loc[1900:]
obs_temp.plot()
