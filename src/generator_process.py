
import csv
import tracemalloc
from collections import defaultdict
from pathlib import Path

# Tələbə ID-si
SID = 2026201119

# Layihənin əsas qovluğundakı CSV faylı
BASE_DIR = Path(__file__).resolve().parent.parent
FILE = BASE_DIR / f"sales_{SID}.csv"


def read_sales(filename):
    """CSV faylını sətir-sətir oxuyan generator."""

    with open(filename, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            yield row


def process_sales(filename):

    totals = defaultdict(float)

    comma_count = 0
    invalid_count = 0
    processed_count = 0

    tracemalloc.start()

    for row in read_sales(filename):

        category = row["category"]
        store = row["store"]

        amount_text = row["amount"].strip()

        # Vergüllü onluq ədədləri normallaşdırırıq
        if "," in amount_text:
            comma_count += 1
            amount_text = amount_text.replace(",", ".")

        try:
            amount = float(amount_text)

        except (ValueError, TypeError):
            invalid_count += 1
            continue

        # Kateqoriya və mağazaya görə toplama
        totals[(category, store)] += amount

        processed_count += 1

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print("\n========== GENERATOR RESULTS ==========")

    print("Tələbə ID:", SID)
    print("Emal edilən sətirlər:", processed_count)
    print("Vergüllü amount sayı:", comma_count)
    print("Həqiqətən çevrilməyən sətirlər:", invalid_count)

    print("\nKateqoriya və mağaza üzrə satışlar:")

    for (category, store), total in sorted(totals.items()):
        print(
            category,
            "|",
            store,
            "|",
            round(total, 2)
        )

    print("\nMaksimum yaddaş istifadəsi:",
          round(peak / 1024 / 1024, 2), "MB")

    print("=======================================")


if __name__ == "__main__":
    process_sales(FILE)
