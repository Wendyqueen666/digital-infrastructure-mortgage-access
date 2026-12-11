#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"

hmda_file = (
    base_dir
    / "HMDA"
    / "2018_public__lar_three_year.csv"
)

mapping_file = (
    base_dir
    / "fintech_xlsx"
    / "lender_fintech_2018_2024.csv"
)

output_dir = base_dir / "HMDA_clean"
output_dir.mkdir(exist_ok=True)

output_file = (
    output_dir
    / "hmda_2018_with_fintech.csv"
)

mapping = pd.read_csv(
    mapping_file,
    dtype={"LEI": str}
)

mapping["YEAR"] = pd.to_numeric(
    mapping["YEAR"],
    errors="coerce"
)

mapping_small = (
    mapping[
        ["YEAR", "LEI", "fintech"]
    ]
    .drop_duplicates(
        ["YEAR", "LEI"]
    )
)

print("Mapping rows:", len(mapping_small))
display(mapping_small.head())


# In[2]:


chunksize = 500_000

first_chunk = True
total_rows = 0
matched_rows = 0
fintech_rows = 0

for i, chunk in enumerate(
    pd.read_csv(
        hmda_file,
        chunksize=chunksize,
        dtype={"lei": str},
        low_memory=False
    )
):

    total_rows += len(chunk)

    chunk["activity_year"] = pd.to_numeric(
        chunk["activity_year"],
        errors="coerce"
    )

    chunk = chunk.merge(
        mapping_small,
        left_on=["activity_year", "lei"],
        right_on=["YEAR", "LEI"],
        how="left"
    )

    matched_rows += (
        chunk["fintech"]
        .notna()
        .sum()
    )

    # 先暂时把未匹配设成 0
    chunk["fintech"] = (
        chunk["fintech"]
        .fillna(0)
        .astype(int)
    )

    fintech_rows += chunk["fintech"].sum()

    chunk = chunk.drop(
        columns=["YEAR", "LEI"],
        errors="ignore"
    )

    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    first_chunk = False

    print(
        f"Chunk {i+1}: "
        f"{total_rows:,} rows | "
        f"{matched_rows:,} matched | "
        f"{fintech_rows:,} fintech"
    )

print("\nDONE")

print("Total HMDA rows:", f"{total_rows:,}")
print("Matched lender rows:", f"{matched_rows:,}")
print("Fintech rows:", f"{fintech_rows:,}")
print("Match rate:", matched_rows / total_rows)

print("\nSaved to:")
print(output_file)


# In[3]:


import pandas as pd
from pathlib import Path
import time

base_dir = Path.home() / "Desktop" / "data"

hmda_dir = base_dir / "HMDA"
output_dir = base_dir / "HMDA_clean"
output_dir.mkdir(exist_ok=True)

mapping_file = (
    base_dir
    / "fintech_xlsx"
    / "lender_fintech_2018_2024.csv"
)

# =========================================================
# 1. Load lender-fintech mapping
# =========================================================

mapping = pd.read_csv(
    mapping_file,
    dtype={"LEI": str}
)

mapping["YEAR"] = pd.to_numeric(
    mapping["YEAR"],
    errors="coerce"
)

mapping_small = (
    mapping[
        ["YEAR", "LEI", "fintech"]
    ]
    .drop_duplicates(["YEAR", "LEI"])
)

print("Mapping loaded:", len(mapping_small))


# =========================================================
# 2. HMDA files 2019–2024
# =========================================================

hmda_files = {
    2019: hmda_dir / "2019_public_lar_three_year_csv.csv",
    2020: hmda_dir / "2020_public_lar_three_year_csv.csv",
    2021: hmda_dir / "2021_public_lar_three_year_csv.csv",
    2022: hmda_dir / "2022_public_lar_one_year_csv.csv",
    2023: hmda_dir / "2023_public_lar_one_year_csv.csv",
    2024: hmda_dir / "2024_public_lar_one_year_csv.csv",
}


# =========================================================
# 3. Process each year
# =========================================================

summary = []

for year, hmda_file in hmda_files.items():

    print("\n" + "=" * 60)
    print(f"PROCESSING {year}")
    print("=" * 60)

    output_file = (
        output_dir /
        f"hmda_{year}_with_fintech.csv"
    )

    chunksize = 500_000

    first_chunk = True
    total_rows = 0
    matched_rows = 0
    fintech_rows = 0

    start_time = time.time()

    for i, chunk in enumerate(
        pd.read_csv(
            hmda_file,
            chunksize=chunksize,
            dtype={"lei": str},
            low_memory=False
        )
    ):

        total_rows += len(chunk)

        chunk["activity_year"] = pd.to_numeric(
            chunk["activity_year"],
            errors="coerce"
        )

        chunk = chunk.merge(
            mapping_small,
            left_on=["activity_year", "lei"],
            right_on=["YEAR", "LEI"],
            how="left"
        )

        matched_rows += (
            chunk["fintech"]
            .notna()
            .sum()
        )

        chunk["fintech"] = (
            chunk["fintech"]
            .fillna(0)
            .astype(int)
        )

        fintech_rows += (
            chunk["fintech"]
            .sum()
        )

        chunk = chunk.drop(
            columns=["YEAR", "LEI"],
            errors="ignore"
        )

        chunk.to_csv(
            output_file,
            mode="w" if first_chunk else "a",
            header=first_chunk,
            index=False
        )

        first_chunk = False

        print(
            f"{year} | "
            f"Chunk {i+1} | "
            f"{total_rows:,} rows | "
            f"{matched_rows:,} matched | "
            f"{fintech_rows:,} fintech"
        )

    elapsed_min = (
        time.time() - start_time
    ) / 60

    match_rate = (
        matched_rows / total_rows
    )

    summary.append({
        "year": year,
        "total_rows": total_rows,
        "matched_rows": matched_rows,
        "fintech_rows": fintech_rows,
        "match_rate": match_rate,
        "minutes": elapsed_min
    })

    print(f"\n{year} DONE")
    print("Match rate:", match_rate)
    print("Minutes:", round(elapsed_min, 1))


# =========================================================
# 4. Save summary
# =========================================================

summary_df = pd.DataFrame(summary)

summary_file = (
    output_dir /
    "hmda_fintech_2019_2024_summary.csv"
)

summary_df.to_csv(
    summary_file,
    index=False
)

print("\n" + "=" * 60)
print("ALL YEARS COMPLETE")
print("=" * 60)

display(summary_df)

print("\nSummary saved to:")
print(summary_file)


# In[ ]:




