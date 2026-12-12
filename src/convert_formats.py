
import pandas as pd
import time
import os
from pathlib import Path
import gc

SID = 2026201119

BASE_DIR = Path(__file__).resolve().parent.parent

source = BASE_DIR / f"sales_{SID}.csv"

json_file = BASE_DIR / "sales.jsonl"
snappy_file = BASE_DIR / "sales_snappy.parquet"
zstd_file = BASE_DIR / "sales_zstd.parquet"


# CSV faylını oxuyuruq
print("CSV fayli oxunur...")

df = pd.read_csv(
    source,
    dtype={"amount": "string"}
)

# Amount sütununu rəqəmsal formata çeviririk
df["amount"] = pd.to_numeric(
    df["amount"].str.replace(",", ".", regex=False),
    errors="coerce"
)

print("Sətir sayı:", len(df))
print("Çevrilməyən amount sayı:", df["amount"].isna().sum())


# Üç dəfə ölçmə aparan funksiya
def benchmark(function):

    times = []

    for i in range(3):
        gc.collect()

        start = time.perf_counter()
        function()
        end = time.perf_counter()

        times.append(end - start)

    return sum(times) / 3


# 1. JSON Lines
def write_json():
    df.to_json(
        json_file,
        orient="records",
        lines=True
    )


json_write = benchmark(write_json)


# 2. Parquet Snappy
def write_snappy():
    df.to_parquet(
        snappy_file,
        compression="snappy",
        index=False
    )


snappy_write = benchmark(write_snappy)


# 3. Parquet Zstd
def write_zstd():
    df.to_parquet(
        zstd_file,
        compression="zstd",
        index=False
    )


zstd_write = benchmark(write_zstd)


# Tam oxuma müddəti
json_read = benchmark(
    lambda: pd.read_json(json_file, lines=True)
)

snappy_read = benchmark(
    lambda: pd.read_parquet(snappy_file)
)

zstd_read = benchmark(
    lambda: pd.read_parquet(zstd_file)
)


# Yalnız amount sütununu oxuma müddəti
# JSONL sütun seçərək oxumağı dəstəkləmir.
def read_json_amount():
    data = pd.read_json(json_file, lines=True)
    return data["amount"]


json_amount_read = benchmark(read_json_amount)

snappy_amount_read = benchmark(
    lambda: pd.read_parquet(
        snappy_file,
        columns=["amount"]
    )
)

zstd_amount_read = benchmark(
    lambda: pd.read_parquet(
        zstd_file,
        columns=["amount"]
    )
)


# Faylların ölçüləri
def file_size(filename):
    return round(
        os.path.getsize(filename) / 1024 / 1024, 2
    )


# Nəticələr
print("\n========== FORMAT COMPARISON ==========")

results = [
    ("JSONL", json_file, json_write,
     json_read, json_amount_read),

    ("Parquet Snappy", snappy_file, snappy_write,
     snappy_read, snappy_amount_read),

    ("Parquet Zstd", zstd_file, zstd_write,
     zstd_read, zstd_amount_read)
]

print(
    f"{'Format':<18} {'MB':>10} "
    f"{'Write':>12} {'Read':>12} {'Amount':>12}"
)

for name, filename, write, read, amount_read in results:

    print(
        f"{name:<18} "
        f"{file_size(filename):>10} "
        f"{write:>12.4f} "
        f"{read:>12.4f} "
        f"{amount_read:>12.4f}"
    )

print("=======================================")
