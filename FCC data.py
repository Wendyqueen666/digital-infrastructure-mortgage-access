#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import requests
from pathlib import Path

# =========================
# 1. Save location
# =========================
output_dir = Path.home() / "Desktop" / "data" / "FCC"
output_dir.mkdir(parents=True, exist_ok=True)

# =========================
# 2. FCC dataset IDs
# =========================
datasets = {
    2017: "fnid-qg8r",
    2018: "wucg-w9k9",
    2019: "ws2a-amik",
    2020: "ymd4-xaiz",
    2021: "xvwq-qtaj"
}

# =========================
# 3. Download filtered data
# =========================
for year, dataset_id in datasets.items():

    print(f"\nDownloading FCC {year}...")

    url = f"https://opendata.fcc.gov/resource/{dataset_id}.csv"

    params = {
        "$where": "type='county' AND speed='25' AND tech='acfow'",
        "$limit": 50000
    }

    r = requests.get(url, params=params, timeout=120)

    if r.status_code != 200:
        print("ERROR")
        print("Status:", r.status_code)
        print(r.text[:500])
        break

    from io import StringIO
    df = pd.read_csv(StringIO(r.text))

    print("Rows:", len(df))
    print("Columns:", df.columns.tolist())

    output_file = output_dir / f"fcc_{year}_county_25_3_terrestrial.csv"
    df.to_csv(output_file, index=False)

    print("Saved:", output_file)

print("\nDone.")


# In[2]:


import pandas as pd
import requests
from pathlib import Path
from io import StringIO

# ==========================================
# 1. Save location
# ==========================================
output_dir = Path.home() / "Desktop" / "data" / "FCC"
output_dir.mkdir(parents=True, exist_ok=True)

# FCC Dec 2015 dataset
DATASET_ID = "9tdg-7vpy"

base_url = f"https://opendata.fcc.gov/resource/{DATASET_ID}.csv"

# ==========================================
# 2. First inspect columns
# ==========================================
test_params = {
    "$limit": 5
}

r = requests.get(base_url, params=test_params, timeout=120)
r.raise_for_status()

test = pd.read_csv(StringIO(r.text))

print("2015 FCC columns:")
print(test.columns.tolist())
print(test.head())


# In[ ]:




