#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"
hmda_dir = base_dir / "HMDA"

files = {
    2015: hmda_dir / "hmda_2015_nationwide_all-records_labels.csv",
    2016: hmda_dir / "hmda_2016_nationwide_all-records_labels.csv",
    2017: hmda_dir / "2017_public_lar_three_year.csv"
}

for year, file in files.items():

    print("\n" + "=" * 70)
    print(year)
    print("=" * 70)

    sample = pd.read_csv(
        file,
        nrows=5,
        low_memory=False
    )

    print(sample.columns.tolist())


# In[2]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"

lender_file = base_dir / "hmda-2018-present.xlsx"

lender = pd.read_excel(
    lender_file,
    nrows=5
)

possible_cols = [
    col for col in lender.columns
    if (
        "RESP" in col.upper()
        or "AGENCY" in col.upper()
        or "CODE17" in col.upper()
        or "RSSD" in col.upper()
        or "TAXID" in col.upper()
    )
]

print(possible_cols)

display(
    lender[possible_cols]
)


# In[3]:


possible_cols = [
    "CODE17",
    "HMPRID",
    "RSSD",
    "NAMET",
    "LEI"
]

display(lender[possible_cols])


# In[4]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"

lender_file = base_dir / "hmda-2018-present.xlsx"

# 读取真正需要的列
legacy_map = pd.read_excel(
    lender_file,
    usecols=[
        "CODE17",
        "HMPRID",
        "RSSD",
        "NAMET",
        "LEI"
    ]
)

# 转数字
legacy_map["agency_code"] = pd.to_numeric(
    legacy_map["CODE17"],
    errors="coerce"
)

legacy_map["respondent_id_num"] = pd.to_numeric(
    legacy_map["HMPRID"],
    errors="coerce"
)

legacy_map["rssd"] = pd.to_numeric(
    legacy_map["RSSD"],
    errors="coerce"
)

# 去掉没有 legacy identifier 的 lender
legacy_map = legacy_map[
    legacy_map["agency_code"].notna()
    &
    legacy_map["respondent_id_num"].notna()
].copy()

# 一个旧 lender 只留一条
legacy_map = (
    legacy_map[
        [
            "agency_code",
            "respondent_id_num",
            "rssd",
            "NAMET",
            "LEI"
        ]
    ]
    .drop_duplicates(
        ["agency_code", "respondent_id_num"]
    )
)

print("Legacy mapping rows:", len(legacy_map))
display(legacy_map.head(20))


# In[5]:


hmda_2017_file = (
    base_dir
    / "HMDA"
    / "2017_public_lar_three_year.csv"
)

test_2017 = pd.read_csv(
    hmda_2017_file,
    nrows=500_000,
    dtype={"respondent_id": str},
    low_memory=False
)

test_2017["agency_code_num"] = pd.to_numeric(
    test_2017["agency_code"],
    errors="coerce"
)

test_2017["respondent_id_num"] = pd.to_numeric(
    test_2017["respondent_id"],
    errors="coerce"
)

test_merge = test_2017.merge(
    legacy_map,
    left_on=[
        "agency_code_num",
        "respondent_id_num"
    ],
    right_on=[
        "agency_code",
        "respondent_id_num"
    ],
    how="left"
)

print("Test rows:", len(test_merge))

print(
    "Matched RSSD:",
    test_merge["rssd"].notna().sum()
)

print(
    "Match rate:",
    test_merge["rssd"].notna().mean()
)


# In[6]:


# 看 2017 respondent_id 有多少能转成数字
test_2017["respondent_id_num_test"] = pd.to_numeric(
    test_2017["respondent_id"],
    errors="coerce"
)

print(
    "Respondent IDs that are numeric:",
    test_2017["respondent_id_num_test"].notna().mean()
)

print("\nExamples of non-numeric respondent IDs:")
print(
    test_2017.loc[
        test_2017["respondent_id_num_test"].isna(),
        "respondent_id"
    ]
    .dropna()
    .drop_duplicates()
    .head(30)
    .tolist()
)


# In[7]:


lender_full = pd.read_excel(
    lender_file,
    usecols=["CODE17", "HMPRID", "RSSD", "NAMET"],
    dtype=str
)

print(lender_full.head(20))

print("\nHMPRID examples:")
print(
    lender_full["HMPRID"]
    .dropna()
    .drop_duplicates()
    .head(30)
    .tolist()
)


# In[8]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"

legacy_lender_file = base_dir / "hmda-1990-2017.xlsx"

legacy_lender = pd.read_excel(
    legacy_lender_file,
    nrows=10
)

print(legacy_lender.columns.tolist())
display(legacy_lender)


# In[9]:


possible_cols = [
    col for col in legacy_lender.columns
    if (
        "YEAR" in col.upper()
        or "AGENCY" in col.upper()
        or "RESP" in col.upper()
        or "RSSD" in col.upper()
        or "ID" in col.upper()
        or "NAME" in col.upper()
    )
]

print(possible_cols)

display(
    legacy_lender[possible_cols]
)


# In[10]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"

legacy_file = base_dir / "hmda-1990-2017.xlsx"

legacy = pd.read_excel(
    legacy_file,
    usecols=["YEAR", "HMPRID", "HMPDYN", "CODE", "RSSD", "NAMET"],
    dtype=str
)

legacy_2017 = legacy[
    legacy["YEAR"].astype(str).str.strip().eq("2017")
].copy()

legacy_2017["agency_key"] = (
    legacy_2017["CODE"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
)

legacy_2017["respondent_key"] = (
    legacy_2017["HMPDYN"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
    .str.upper()
)

legacy_2017 = legacy_2017[
    ~legacy_2017["respondent_key"].isin(["NAN", ""])
].copy()

legacy_2017 = (
    legacy_2017[
        ["agency_key", "respondent_key", "RSSD", "NAMET"]
    ]
    .drop_duplicates(
        ["agency_key", "respondent_key"]
    )
)

print("2017 legacy mapping rows:", len(legacy_2017))
display(legacy_2017.head())


# In[11]:


hmda_2017_file = (
    base_dir
    / "HMDA"
    / "2017_public_lar_three_year.csv"
)

test_2017 = pd.read_csv(
    hmda_2017_file,
    nrows=500_000,
    dtype={
        "respondent_id": str,
        "agency_code": str
    },
    low_memory=False
)

test_2017["agency_key"] = (
    test_2017["agency_code"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
)

test_2017["respondent_key"] = (
    test_2017["respondent_id"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
    .str.upper()
)

test_merge = test_2017.merge(
    legacy_2017,
    on=["agency_key", "respondent_key"],
    how="left"
)

print("Test rows:", len(test_merge))
print("Matched RSSD:", test_merge["RSSD"].notna().sum())
print("Match rate:", test_merge["RSSD"].notna().mean())


# In[12]:


import pandas as pd
from pathlib import Path
import time

base_dir = Path.home() / "Desktop" / "data"

hmda_dir = base_dir / "HMDA"
output_dir = base_dir / "HMDA_clean"
output_dir.mkdir(exist_ok=True)

legacy_file = base_dir / "hmda-1990-2017.xlsx"

fintech_file = (
    base_dir
    / "fintech_xlsx"
    / "fintech_classification_clean.csv"
)

# =========================================================
# 1. Load legacy lender file
# =========================================================

legacy = pd.read_excel(
    legacy_file,
    usecols=[
        "YEAR",
        "HMPRID",
        "HMPDYN",
        "CODE",
        "RSSD",
        "NAMET"
    ],
    dtype=str
)

legacy["YEAR"] = pd.to_numeric(
    legacy["YEAR"],
    errors="coerce"
)

legacy["agency_key"] = (
    legacy["CODE"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
)

# 2015–2016 use HMPRID
legacy["hmprid_key"] = (
    legacy["HMPRID"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
    .str.upper()
)

# 2017 uses HMPDYN
legacy["hmpdyn_key"] = (
    legacy["HMPDYN"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
    .str.upper()
)

legacy["rssd"] = pd.to_numeric(
    legacy["RSSD"],
    errors="coerce"
)

print("Legacy lender file loaded:", len(legacy))


# =========================================================
# 2. Load fintech lender list
# =========================================================

fintech = pd.read_csv(fintech_file)

fintech["rssd"] = pd.to_numeric(
    fintech["rssd"],
    errors="coerce"
)

fintech_rssd = set(
    fintech["rssd"]
    .dropna()
    .astype("int64")
)

print("Fintech RSSD IDs:", len(fintech_rssd))


# In[13]:


# 直接从原始 fintech classification Excel 读取

fintech_excel = (
    base_dir
    / "fintech_xlsx"
    / "fintech_classification.xlsx"
)

fintech_raw = pd.read_excel(
    fintech_excel,
    header=5
)

# RSSD 转数字
fintech_raw["rssd"] = pd.to_numeric(
    fintech_raw["entity RSSD ID"],
    errors="coerce"
)

# 只保留真正的 lender RSSD
fintech_rssd = set(
    fintech_raw["rssd"]
    .dropna()
    .astype("int64")
    .unique()
)

print("Fintech RSSD IDs:", len(fintech_rssd))


# In[14]:


import pandas as pd
import numpy as np

fintech_raw = pd.read_excel(
    fintech_excel,
    header=5
)

fintech_raw["rssd"] = pd.to_numeric(
    fintech_raw["entity RSSD ID"],
    errors="coerce"
)

# 按原 Excel 的 section 给 start year
fintech_raw["fintech_start_year"] = np.nan

# 2016 or earlier section
fintech_raw.loc[2:7, "fintech_start_year"] = 2016

# 2017 section
fintech_raw.loc[10:, "fintech_start_year"] = 2017

# 只保留真正 lender
fintech_clean = fintech_raw[
    fintech_raw["rssd"].notna()
].copy()

# 同一家 lender 如果两组都出现，
# 保留最早 fintech year
fintech_clean = (
    fintech_clean
    .groupby("rssd", as_index=False)
    .agg(
        name=("name", "first"),
        fintech_start_year=("fintech_start_year", "min")
    )
)

fintech_clean["rssd"] = (
    fintech_clean["rssd"]
    .astype("int64")
)

fintech_clean["fintech_start_year"] = (
    fintech_clean["fintech_start_year"]
    .astype("int64")
)

print("Unique fintech lenders:", len(fintech_clean))

print(
    fintech_clean.groupby(
        "fintech_start_year"
    ).size()
)

display(fintech_clean)


# In[15]:


import pandas as pd
from pathlib import Path
import time

# =========================================================
# 0. Paths
# =========================================================
base_dir = Path.home() / "Desktop" / "data"

hmda_dir = base_dir / "HMDA"
output_dir = base_dir / "HMDA_clean"
output_dir.mkdir(exist_ok=True)

legacy_file = base_dir / "hmda-1990-2017.xlsx"

fintech_excel = (
    base_dir
    / "fintech_xlsx"
    / "fintech_classification.xlsx"
)

# =========================================================
# 1. Load 1990–2017 HMDA Lender File
# =========================================================
print("Loading legacy lender file...")

legacy = pd.read_excel(
    legacy_file,
    usecols=[
        "YEAR",
        "HMPRID",
        "HMPDYN",
        "CODE",
        "RSSD",
        "NAMET"
    ],
    dtype=str
)

legacy["YEAR"] = pd.to_numeric(
    legacy["YEAR"],
    errors="coerce"
)

legacy["agency_key"] = (
    legacy["CODE"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
)

# 2015–2016 use HMPRID
legacy["hmprid_key"] = (
    legacy["HMPRID"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
    .str.upper()
)

# 2017 use HMPDYN
legacy["hmpdyn_key"] = (
    legacy["HMPDYN"]
    .astype(str)
    .str.replace(r"\.0$", "", regex=True)
    .str.strip()
    .str.upper()
)

legacy["rssd"] = pd.to_numeric(
    legacy["RSSD"],
    errors="coerce"
)

print("Legacy lender rows:", f"{len(legacy):,}")


# =========================================================
# 2. Build Fuster fintech RSSD list
# =========================================================
fintech_raw = pd.read_excel(
    fintech_excel,
    header=5
)

fintech_raw["rssd"] = pd.to_numeric(
    fintech_raw["entity RSSD ID"],
    errors="coerce"
)

fintech_rssd = set(
    fintech_raw["rssd"]
    .dropna()
    .astype("int64")
    .unique()
)

print("Unique fintech RSSD IDs:", len(fintech_rssd))


# In[16]:


# =========================================================
# 3. HMDA files
# =========================================================
hmda_files = {
    2015: hmda_dir / "hmda_2015_nationwide_all-records_labels.csv",
    2016: hmda_dir / "hmda_2016_nationwide_all-records_labels.csv",
    2017: hmda_dir / "2017_public_lar_three_year.csv"
}

summary = []


# =========================================================
# 4. Process 2015–2017
# =========================================================
for year, hmda_file in hmda_files.items():

    print("\n" + "=" * 70)
    print(f"PROCESSING {year}")
    print("=" * 70)

    # -----------------------------------------------------
    # Year-specific lender mapping
    # -----------------------------------------------------
    lender_year = legacy[
        legacy["YEAR"].eq(year)
    ].copy()

    if year in [2015, 2016]:

        # Old HMDA:
        # agency_code + respondent_id
        # ->
        # CODE + HMPRID
        lender_map = (
            lender_year[
                [
                    "agency_key",
                    "hmprid_key",
                    "rssd",
                    "NAMET"
                ]
            ]
            .rename(
                columns={
                    "hmprid_key": "respondent_key"
                }
            )
        )

    else:

        # 2017 three-year LAR:
        # agency_code + respondent_id
        # ->
        # CODE + HMPDYN
        lender_map = (
            lender_year[
                [
                    "agency_key",
                    "hmpdyn_key",
                    "rssd",
                    "NAMET"
                ]
            ]
            .rename(
                columns={
                    "hmpdyn_key": "respondent_key"
                }
            )
        )

    lender_map = lender_map[
        ~lender_map["respondent_key"].isin(
            ["NAN", ""]
        )
    ].copy()

    lender_map = (
        lender_map
        .drop_duplicates(
            ["agency_key", "respondent_key"]
        )
    )

    print(
        "Lender mapping rows:",
        f"{len(lender_map):,}"
    )

    # -----------------------------------------------------
    # Output file
    # -----------------------------------------------------
    output_file = (
        output_dir /
        f"hmda_{year}_with_fintech_candidate.csv"
    )

    chunksize = 500_000

    first_chunk = True

    total_rows = 0
    matched_rows = 0
    fintech_rows = 0

    start_time = time.time()

    # -----------------------------------------------------
    # Read HMDA in chunks
    # -----------------------------------------------------
    for i, chunk in enumerate(
        pd.read_csv(
            hmda_file,
            chunksize=chunksize,
            dtype={
                "respondent_id": str,
                "agency_code": str
            },
            low_memory=False
        )
    ):

        total_rows += len(chunk)

        # -----------------------------
        # Clean agency code
        # -----------------------------
        chunk["agency_key"] = (
            chunk["agency_code"]
            .astype(str)
            .str.replace(
                r"\.0$",
                "",
                regex=True
            )
            .str.strip()
        )

        # -----------------------------
        # Clean respondent ID
        # -----------------------------
        chunk["respondent_key"] = (
            chunk["respondent_id"]
            .astype(str)
            .str.replace(
                r"\.0$",
                "",
                regex=True
            )
            .str.strip()
            .str.upper()
        )

        # -----------------------------
        # Merge lender mapping
        # -----------------------------
        chunk = chunk.merge(
            lender_map,
            on=[
                "agency_key",
                "respondent_key"
            ],
            how="left"
        )

        matched_rows += (
            chunk["rssd"]
            .notna()
            .sum()
        )

        # -----------------------------
        # Fintech candidate
        # -----------------------------
        chunk["fintech_candidate"] = (
            chunk["rssd"]
            .isin(fintech_rssd)
            .astype("int8")
        )

        fintech_rows += (
            chunk["fintech_candidate"]
            .sum()
        )

        # -----------------------------
        # Save chunk
        # -----------------------------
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
            f"{fintech_rows:,} fintech candidates"
        )

    # -----------------------------------------------------
    # Summary for year
    # -----------------------------------------------------
    elapsed_min = (
        time.time() - start_time
    ) / 60

    match_rate = (
        matched_rows / total_rows
        if total_rows > 0
        else None
    )

    summary.append({
        "year": year,
        "total_rows": total_rows,
        "matched_rows": matched_rows,
        "match_rate": match_rate,
        "fintech_candidate_rows": fintech_rows,
        "minutes": elapsed_min
    })

    print("\n" + "-" * 50)
    print(f"{year} DONE")
    print("Total rows:", f"{total_rows:,}")
    print("Matched:", f"{matched_rows:,}")
    print("Match rate:", match_rate)
    print(
        "Fintech candidates:",
        f"{fintech_rows:,}"
    )
    print(
        "Minutes:",
        round(elapsed_min, 1)
    )


# =========================================================
# 5. Save summary
# =========================================================
summary_df = pd.DataFrame(summary)

summary_file = (
    output_dir /
    "hmda_legacy_2015_2017_summary.csv"
)

summary_df.to_csv(
    summary_file,
    index=False
)

print("\n" + "=" * 70)
print("2015–2017 COMPLETE")
print("=" * 70)

display(summary_df)

print("\nSummary saved to:")
print(summary_file)


# In[17]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"

shares_file = (
    base_dir
    / "fintech_xlsx"
    / "lender_national_shares.xlsx"
)

# 先看 Excel 有哪些 sheet
xls = pd.ExcelFile(shares_file)

print("Sheet names:")
print(xls.sheet_names)


# In[18]:


# 每个 sheet 先看前 15 行，确认结构
for sheet in xls.sheet_names:

    print("\n" + "=" * 70)
    print("SHEET:", sheet)
    print("=" * 70)

    temp = pd.read_excel(
        shares_file,
        sheet_name=sheet,
        header=None,
        nrows=15
    )

    display(temp)


# In[19]:


shares_2015 = pd.read_excel(
    shares_file,
    sheet_name="CY2015",
    header=0
)

print(shares_2015.columns.tolist())
display(shares_2015.head(20))


# In[20]:


fintech_2015_names = (
    shares_2015[
        shares_2015["FinTech Firm"]
        .astype(str)
        .str.strip()
        .str.lower()
        .eq("yes")
    ]["Lender Name"]
    .dropna()
    .astype(str)
    .str.strip()
    .tolist()
)

print("2015 FinTech lenders:")
print(fintech_2015_names)

print(
    "Number of 2015 FinTech lenders:",
    len(fintech_2015_names)
)


# In[21]:


# =========================================================
# Formal FinTech RSSD sets for 2015–2017
# =========================================================

# 2015: confirmed from CY2015 lender_national_shares
fintech_rssd_2015 = {
    3870679,  # QUICKEN LOANS
    3870099,  # GUARANTEED RATE INC.
    3958157   # MOVEMENT MORTGAGE, LLC
}

# 2016: lenders classified as fintech by 2016
fintech_rssd_2016 = set(
    fintech_clean.loc[
        fintech_clean["fintech_start_year"] <= 2016,
        "rssd"
    ].astype(int)
)

# 2017: all lenders classified as fintech by 2017
fintech_rssd_2017 = set(
    fintech_clean.loc[
        fintech_clean["fintech_start_year"] <= 2017,
        "rssd"
    ].astype(int)
)

print("2015:", len(fintech_rssd_2015), fintech_rssd_2015)
print("2016:", len(fintech_rssd_2016))
print("2017:", len(fintech_rssd_2017))


# In[22]:


import pandas as pd
from pathlib import Path

base_dir = Path.home() / "Desktop" / "data"
hmda_clean_dir = base_dir / "HMDA_clean"

fintech_sets = {
    2015: fintech_rssd_2015,
    2016: fintech_rssd_2016,
    2017: fintech_rssd_2017
}

for year in [2015, 2016, 2017]:

    print("\n" + "=" * 60)
    print("PROCESSING", year)
    print("=" * 60)

    input_file = (
        hmda_clean_dir /
        f"hmda_{year}_with_fintech_candidate.csv"
    )

    output_file = (
        hmda_clean_dir /
        f"hmda_{year}_with_fintech.csv"
    )

    first_chunk = True
    total_rows = 0
    fintech_rows = 0

    for i, chunk in enumerate(
        pd.read_csv(
            input_file,
            chunksize=500_000,
            low_memory=False
        )
    ):

        chunk["rssd"] = pd.to_numeric(
            chunk["rssd"],
            errors="coerce"
        )

        # 正式的年度 fintech indicator
        chunk["fintech"] = (
            chunk["rssd"]
            .isin(fintech_sets[year])
            .astype("int8")
        )

        total_rows += len(chunk)
        fintech_rows += chunk["fintech"].sum()

        # fintech_candidate 已经不需要
        chunk = chunk.drop(
            columns=["fintech_candidate"],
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
            f"{year} | Chunk {i+1} | "
            f"{total_rows:,} rows | "
            f"{fintech_rows:,} fintech"
        )

    print(
        f"\n{year} DONE | "
        f"Total: {total_rows:,} | "
        f"Fintech: {fintech_rows:,} | "
        f"Share: {fintech_rows / total_rows:.4%}"
    )


# In[ ]:




