import json
import os
from pathlib import Path
import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

# ======================================================
# Configuration
# ======================================================

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = "google/gemma-4-31b-it:free"

client = OpenAI(
    api_key=API_KEY,
    base_url=os.getenv("base_url")
)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "dfpi_raw.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" /"processed"/ "extracted_records.json"


# ======================================================
# Prompt
# ======================================================

PROMPT = """
You are an expert fraud intelligence analyst.
Extract structured fraud intelligence from the following DFPI cryptocurrency scam complaint.
ENCODING RULES
- Use ONLY information explicitly stated in the complaint.
- Do NOT infer or hallucinate facts.
- Use ONLY the standardized labels provided.
- Multi-label fields may contain multiple values.
- If information is unavailable:
  - arrays -> []
  - numeric values -> null
- Return ONLY valid JSON.
---------------------------------------
Allowed Scam Types
fraudulent_trading_platform
pig_butchering
imposter_scam
investment_group
romance_scam
advance_fee
liquidity_mining
signal_selling
hacking
crypto_giveaway
asset_recovery
---------------------------------------
Allowed Communication Channels
whatsapp
telegram
facebook
instagram
linkedin
wechat
twitter
youtube
discord
phone
email
text_message
dating_app
matrimony_site
---------------------------------------
Allowed Scam Tactics
grooming
fake_fees
withdrawal_blocked
small_profit_first
guaranteed_returns
investment_coaching
platform_switch
domain_hopping
impersonation
---------------------------------------
Allowed Cryptocurrencies
BTC
ETH
USDT
USDC
BNB
SOL
XRP
OTHER
---------------------------------------
Return ONLY this JSON structure.
{
  "scam_types": [],
  "other_scam_types": [],
  "channels": [],
  "tactics": [],
  "domains": [],
  "wallet_addresses": [],
  "cryptocurrencies": [],
  "loss_amount_usd": null,
  "demanded_amount_usd": null
}
Complaint:
{complaint}
"""

# ======================================================
# Load CSV
# ======================================================

df = pd.read_csv(INPUT_FILE)

results = []

# ======================================================
# Process Each Complaint
# ======================================================

for index, row in df.iterrows():

    complaint = str(row["complaint_narrative"])

    prompt = PROMPT.replace("{complaint}", complaint)

    try:

        response = client.chat.completions.create(
            model=MODEL,
            temperature=0,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        content = response.choices[0].message.content.strip()

        # Remove markdown code fences if present
        content = content.replace("```json", "").replace("```", "").strip()

        extracted = json.loads(content)

        record = {
            "case_id": f"DFPI-{index+1:04d}",
            "primary_subject": row["primary_subject"],
            "reported_scam_type": row["scam_type"],
            "website": row["website"],
            "complaint_text": complaint,
            **extracted
        }

        results.append(record)

        print(f"✓ Processed {record['case_id']}")

    except Exception as e:

        print(f"✗ Failed DFPI-{index+1:04d}")
        print(e)

# ======================================================
# Save Output
# ======================================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4, ensure_ascii=False)

print(f"\nCompleted.")
print(f"Saved {len(results)} records to {OUTPUT_FILE}")