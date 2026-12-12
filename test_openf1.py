import requests
import pandas as pd

BASE = "https://api.openf1.org/v1"

def get(endpoint, **params):
    r = requests.get(f"{BASE}/{endpoint}", params=params, timeout=60)
    r.raise_for_status()
    return pd.DataFrame(r.json())

# 1. Find the 2024 Spanish GP race session
sessions = get("sessions", year=2024, country_name="Spain", session_name="Race")
print(sessions.T)
session_key = int(sessions.loc[0, "session_key"])
print("session_key:", session_key)

# 2. Pull each table for the whole race (no driver filter = fewer requests)
laps = get("laps", session_key=session_key)
stints = get("stints", session_key=session_key)
pits = get("pit", session_key=session_key)
drivers = get("drivers", session_key=session_key)
rc = get("race_control", session_key=session_key)

for name, df in [("laps", laps), ("stints", stints), ("pits", pits),
                 ("drivers", drivers), ("race_control", rc)]:
    print(f"\n{name}: {df.shape}")
    print(df.columns.tolist())

print("\nCompounds used:")
print(stints["compound"].value_counts())
