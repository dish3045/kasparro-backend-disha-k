import csv
from pathlib import Path

# Absolute-safe path (works locally + Docker)
CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "source_quirky.csv"


def fetch_quirky_csv_data(session=None, cursor=None):
    """
    Reads a quirky CSV with mismatched column names and normalizes fields.
    """

    records = []

    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Quirky CSV not found at {CSV_PATH}")

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            record_id = row.get("identifier") or row.get("id")
            name = row.get("full_name") or row.get("name")
            value = row.get("val") or row.get("value")

            # Skip invalid rows (schema safety)
            if not record_id or not name:
                continue

            records.append({
                "id": str(record_id),
                "name": name.strip(),
                "value": int(value) if value is not None else 0,
            })

    # Cursor not needed for static CSV
    return records, None
