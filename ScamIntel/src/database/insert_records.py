from pathlib import Path
import sqlite3
import json

# --------------------------------------------------
# Paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_PATH = PROJECT_ROOT / "data" / "scamintel.db"

JSON_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "llm_records.json"
)

# --------------------------------------------------
# Connect Database
# --------------------------------------------------

connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()

# --------------------------------------------------
# Load JSON
# --------------------------------------------------


INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "extracted_records.json"
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    records = json.load(f)
# --------------------------------------------------
# Insert Records
# --------------------------------------------------

for record in records:

    cursor.execute(
        """
        INSERT OR REPLACE INTO fraud_cases
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (

            record["case_id"],

            record["complaint_text"],

            record["reported_scam_type"],

            json.dumps(record["scam_types"]),

            json.dumps(record["other_scam_types"]),

            json.dumps(record["channels"]),

            json.dumps(record["tactics"]),

            json.dumps(record["domains"]),

            json.dumps(record["wallet_addresses"]),

            json.dumps(record["cryptocurrencies"]),

            record["loss_amount_usd"],

            record["demanded_amount_usd"]

        )
    )

connection.commit()

connection.close()

print(f"Inserted {len(records)} records.")