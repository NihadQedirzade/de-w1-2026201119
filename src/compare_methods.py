
import csv
import time
import tracemalloc
import pandas as pd
import duckdb

from collections import defaultdict
from pathlib import Path


SID = 2026201119
BASE_DIR = Path(__file__).resolve().parent.parent
FILE = BASE_DIR / f"sales_{SID}.csv"


# 1. Python Generator
def generator_method():

    totals = defaultdict(float)
    invalid = 0

    with open(FILE, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            amount_text = row["amount"].strip().replace(",", ".")

            try:
                amount = float(amount_text)
            except ValueError:
                invalid += 1
                continue

            key = (row["category"], row["store"])
            totals[key] += amount

    return dict(totals), invalid


# 2. Pandas Chunksize
def pandas_method():

    totals = defaultdict(float)
    invalid = 0

    for chunk in pd.read_csv(
            FILE,
            chunksize=50000,
            dtype={"amount": str}
    ):

        values = pd.to_numeric(
            chunk["amount"].str.replace(
                ",", ".", regex=False
            ),
            errors="coerce"
        )

        invalid += int(values.isna().sum())

        chunk["amount"] = values
        chunk = chunk.dropna(subset=["amount"])

        grouped = chunk.groupby(
            ["category", "store"]
        )["amount"].sum()

        for key, value in grouped.items():
            totals[key] += float(value)

    return dict(totals), invalid


# 3. DuckDB
def duckdb_method():

    connection = duckdb.connect()

    file_path = FILE.as_posix().replace("'", "''")

    query = f"""
        SELECT
            category,
            store,
            SUM(
                TRY_CAST(
                    REPLACE(amount, ',', '.') AS DOUBLE
                )
            ) AS total
        FROM read_csv(
            '{file_path}',
            all_varchar = true
        )
        GROUP BY category, store
    """

    rows = connection.execute(query).fetchall()

    invalid = connection.execute(f"""
        SELECT COUNT(*)
        FROM read_csv('{file_path}', all_varchar=true)
        WHERE TRY_CAST(
            REPLACE(amount, ',', '.') AS DOUBLE
        ) IS NULL
    """).fetchone()[0]

    totals = {
        (category, store): float(total)
        for category, store, total in rows
    }

    connection.close()

    return totals, invalid


# Benchmark: hər üsulu 3 dəfə işə salırıq
def benchmark(function):

    times = []
    peaks = []
    result = None
    invalid = 0

    for i in range(3):

        tracemalloc.start()

        start = time.perf_counter()

        result, invalid = function()

        elapsed = time.perf_counter() - start

        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        times.append(elapsed)
        peaks.append(peak / 1024 / 1024)

    return (
        result,
        invalid,
        sum(times) / 3,
        max(peaks)
    )


print("Müqayisə başlayır...")

g_result, g_invalid, g_time, g_memory = benchmark(
    generator_method
)

p_result, p_invalid, p_time, p_memory = benchmark(
    pandas_method
)

d_result, d_invalid, d_time, d_memory = benchmark(
    duckdb_method
)


# Nəticələri müqayisə edirik
def normalize(data):
    return {
        key: round(value, 2)
        for key, value in data.items()
    }


print("\n========== RESULTS ==========")

print("Generator qrupları:", len(g_result))
print("Pandas qrupları:", len(p_result))
print("DuckDB qrupları:", len(d_result))

print("\nGenerator və Pandas eynidir:",
      normalize(g_result) == normalize(p_result))

print("Generator və DuckDB eynidir:",
      normalize(g_result) == normalize(d_result))

print("\nÇevrilməyən sətirlər:")
print("Generator:", g_invalid)
print("Pandas:", p_invalid)
print("DuckDB:", d_invalid)

print("\nPERFORMANCE COMPARISON")

print(f"{'Method':<18} {'Time (s)':>12} {'Memory (MB)':>14}")

print(f"{'Generator':<18} {g_time:>12.4f} {g_memory:>14.2f}")
print(f"{'Pandas':<18} {p_time:>12.4f} {p_memory:>14.2f}")
print(f"{'DuckDB':<18} {d_time:>12.4f} {d_memory:>14.2f}")

print("==============================")
