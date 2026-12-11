#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
import requests
from pathlib import Path
import time
import numpy as np

API_KEY = "a16700af7d76dfb554a21c978a55e0fcaa6a4127"

output_dir = Path.home() / "Desktop" / "data" / "ACS"
output_dir.mkdir(parents=True, exist_ok=True)

years = range(2015, 2025)
all_years = []

def get_census_data(url, params, label):
    r = requests.get(url, params=params, timeout=120)

    if r.status_code != 200:
        print(f"\nERROR in {label}")
        print("Status code:", r.status_code)
        print("Response:", r.text[:500])
        raise RuntimeError(f"Request failed for {label}")

    return r.json()

for year in years:
    print(f"Downloading ACS {year}...")

    # variables available throughout 2015–2024
    detailed_vars = [
        "NAME",
        "B01003_001E",   # population
        "B19013_001E",   # median household income
        "B25003_001E",   # occupied housing units
        "B25003_002E",   # owner occupied
        "B25077_001E",   # median home value
        "B15003_001E",   # population age 25+
        "B15003_022E",   # bachelor's
        "B15003_023E",   # master's
        "B15003_024E",   # professional degree
        "B15003_025E"    # doctorate
    ]

    # Internet variables only from 2017 onward
    if year >= 2017:
        detailed_vars += [
            "B28002_001E",
            "B28002_002E"
        ]

    detail_url = f"https://api.census.gov/data/{year}/acs/acs5"
    detail_params = {
        "get": ",".join(detailed_vars),
        "for": "county:*",
        "key": API_KEY
    }

    detail_data = get_census_data(
        detail_url,
        detail_params,
        f"{year} Detailed Tables"
    )

    df_detail = pd.DataFrame(
        detail_data[1:],
        columns=detail_data[0]
    )

    subject_vars = [
        "S1701_C03_001E",  # poverty rate
        "S2301_C04_001E"   # unemployment rate
    ]

    subject_url = f"https://api.census.gov/data/{year}/acs/acs5/subject"
    subject_params = {
        "get": ",".join(subject_vars),
        "for": "county:*",
        "key": API_KEY
    }

    subject_data = get_census_data(
        subject_url,
        subject_params,
        f"{year} Subject Tables"
    )

    df_subject = pd.DataFrame(
        subject_data[1:],
        columns=subject_data[0]
    )

    df = df_detail.merge(
        df_subject,
        on=["state", "county"],
        how="left"
    )

    df["year"] = year
    df["county_fips"] = df["state"] + df["county"]

    all_years.append(df)

    time.sleep(0.2)

acs = pd.concat(all_years, ignore_index=True)

numeric_cols = [
    "B01003_001E",
    "B19013_001E",
    "B25003_001E",
    "B25003_002E",
    "B25077_001E",
    "B15003_001E",
    "B15003_022E",
    "B15003_023E",
    "B15003_024E",
    "B15003_025E",
    "S1701_C03_001E",
    "S2301_C04_001E"
]

for col in numeric_cols:
    acs[col] = pd.to_numeric(acs[col], errors="coerce")

# Internet columns only exist for some years
for col in ["B28002_001E", "B28002_002E"]:
    if col in acs.columns:
        acs[col] = pd.to_numeric(acs[col], errors="coerce")

acs["population"] = acs["B01003_001E"]
acs["median_household_income"] = acs["B19013_001E"]
acs["poverty_rate"] = acs["S1701_C03_001E"]
acs["unemployment_rate"] = acs["S2301_C04_001E"]

acs["homeownership_rate"] = (
    acs["B25003_002E"] /
    acs["B25003_001E"] * 100
)

acs["median_home_value"] = acs["B25077_001E"]

acs["bachelor_plus_rate"] = (
    (
        acs["B15003_022E"]
        + acs["B15003_023E"]
        + acs["B15003_024E"]
        + acs["B15003_025E"]
    )
    / acs["B15003_001E"] * 100
)

# 2015–2016 will remain missing
acs["internet_subscription_rate"] = np.nan

mask = (
    acs["B28002_001E"].notna()
    & acs["B28002_002E"].notna()
)

acs.loc[mask, "internet_subscription_rate"] = (
    acs.loc[mask, "B28002_002E"]
    / acs.loc[mask, "B28002_001E"]
    * 100
)

final_cols = [
    "year",
    "state",
    "county",
    "county_fips",
    "NAME",
    "population",
    "median_household_income",
    "poverty_rate",
    "unemployment_rate",
    "homeownership_rate",
    "median_home_value",
    "bachelor_plus_rate",
    "internet_subscription_rate"
]

acs_final = acs[final_cols].copy()

output_file = output_dir / "acs_county_2015_2024.csv"
acs_final.to_csv(output_file, index=False)

print("\nDONE")
print("Saved to:", output_file)
print("Rows:", f"{len(acs_final):,}")
print("Years:", acs_final["year"].min(), "-", acs_final["year"].max())


# In[ ]:




