from pathlib import Path
import sqlite3

# --------------------------------------------------
# Project Paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_PATH = PROJECT_ROOT / "data" / "scamintel.db"

DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# Connect
# --------------------------------------------------

connection = sqlite3.connect(DATABASE_PATH)

cursor = connection.cursor()

# --------------------------------------------------
# Create Table
# --------------------------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS fraud_cases (

    case_id TEXT PRIMARY KEY,

    complaint_text TEXT NOT NULL,

    reported_scam_type TEXT,

    scam_types TEXT,

    other_scam_types TEXT,

    channels TEXT,

    tactics TEXT,

    domains TEXT,

    wallet_addresses TEXT,

    cryptocurrencies TEXT,

    loss_amount_usd REAL,

    demanded_amount_usd REAL

);
""")

connection.commit()

connection.close()

print(f"Database created successfully:\n{DATABASE_PATH}")