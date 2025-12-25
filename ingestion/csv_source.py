import csv
from pathlib import Path

CSV_PATH = Path("data/source.csv")

def fetch_csv_data(session, cursor=None):
    records = []
    with open(CSV_PATH) as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records, None
