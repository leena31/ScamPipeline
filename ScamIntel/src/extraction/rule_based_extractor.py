import json
import os
import re
from pathlib import Path
import pandas as pd

# ======================================================
# Configuration
# ======================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "dfpi_raw.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" /"processed"/ "rulebased_extracted_records.json"



# ======================================================
# Taxonomies
# ======================================================

SCAM_TYPE_RULES = {
    "pig_butchering": [
        "pig butchering",
        "romantic relationship",
        "matrimony",
        "dating",
        "dating app",
        "relationship"
    ],

    "fraudulent_trading_platform": [
        "trading platform",
        "exchange",
        "investment platform",
        "crypto platform"
    ],

    "romance_scam": [
        "romance",
        "boyfriend",
        "girlfriend",
        "lover"
    ],

    "advance_fee": [
        "tax",
        "taxes",
        "security deposit",
        "withdrawal fee",
        "certification fee",
        "fee"
    ],

    "investment_group": [
        "investment group",
        "investment club"
    ],

    "signal_selling": [
        "signal",
        "trading signal"
    ],

    "liquidity_mining": [
        "liquidity mining"
    ],

    "imposter_scam": [
        "impersonating",
        "pretended",
        "claimed to be"
    ],

    "crypto_giveaway": [
        "giveaway"
    ],

    "asset_recovery": [
        "recover my funds",
        "recovery company"
    ],

    "hacking": [
        "hack",
        "hacked"
    ]
}

CHANNEL_RULES = {
    "whatsapp": ["whatsapp"],
    "telegram": ["telegram"],
    "facebook": ["facebook"],
    "instagram": ["instagram"],
    "linkedin": ["linkedin"],
    "wechat": ["wechat"],
    "twitter": ["twitter", "x.com"],
    "youtube": ["youtube"],
    "discord": ["discord"],
    "phone": ["phone", "phone call", "called"],
    "email": ["email"],
    "text_message": ["text message", "sms", "texted"],
    "dating_app": ["dating app", "dating website", "dating site"],
    "matrimony_site": ["matrimony"]
}

TACTIC_RULES = {
    "grooming": [
        "relationship",
        "built trust",
        "became friends",
        "after several weeks"
    ],

    "fake_fees": [
        "tax",
        "security deposit",
        "withdrawal fee",
        "certification fee"
    ],

    "withdrawal_blocked": [
        "unable to withdraw",
        "could not withdraw",
        "withdraw funds",
        "withdrawal denied"
    ],

    "small_profit_first": [
        "small withdrawal",
        "initial withdrawal"
    ],

    "guaranteed_returns": [
        "guaranteed",
        "10% return",
        "high returns"
    ],

    "investment_coaching": [
        "provided instructions",
        "taught",
        "guided",
        "coach"
    ],

    "platform_switch": [
        "continue on whatsapp",
        "move to telegram"
    ],

    "domain_hopping": [
        "another website",
        "new website"
    ],

    "impersonation": [
        "claimed to be",
        "pretended"
    ]
}

CRYPTO_RULES = [
    "BTC",
    "ETH",
    "USDT",
    "USDC",
    "BNB",
    "SOL",
    "XRP"
]

# ======================================================
# Regex
# ======================================================

DOMAIN_REGEX = r"\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b"

LOSS_REGEX = r"\$([\d,]+)"

# Simplified wallet patterns
ETH_WALLET = r"0x[a-fA-F0-9]{40}"
BTC_WALLET = r"\b(?:bc1|[13])[a-zA-HJ-NP-Z0-9]{25,62}\b"

# ======================================================
# Helper
# ======================================================

def keyword_extract(text, mapping):
    text = text.lower()
    found = []

    for label, keywords in mapping.items():
        for keyword in keywords:
            if keyword.lower() in text:
                found.append(label)
                break

    return sorted(set(found))

# ======================================================
# Load Data
# ======================================================

df = pd.read_csv(INPUT_FILE)

results = []

# ======================================================
# Process
# ======================================================

for idx, row in df.iterrows():

    complaint = str(row["complaint_narrative"])

    domains = sorted(set(re.findall(DOMAIN_REGEX, complaint)))

    wallets = sorted(set(
        re.findall(ETH_WALLET, complaint) +
        re.findall(BTC_WALLET, complaint)
    ))

    cryptocurrencies = []

    for coin in CRYPTO_RULES:
        if coin.lower() in complaint.lower():
            cryptocurrencies.append(coin)

    loss = None

    amounts = re.findall(LOSS_REGEX, complaint)

    if amounts:
        try:
            loss = float(amounts[-1].replace(",", ""))
        except ValueError:
            pass

    record = {
        "case_id": f"DFPI-{idx+1:04d}",
        "complaint_text": complaint,
        "reported_scam_type": row["scam_type"],

        "scam_types": keyword_extract(
            complaint,
            SCAM_TYPE_RULES
        ),

        "other_scam_types": [],

        "channels": keyword_extract(
            complaint,
            CHANNEL_RULES
        ),

        "tactics": keyword_extract(
            complaint,
            TACTIC_RULES
        ),

        "domains": domains,

        "wallet_addresses": wallets,

        "cryptocurrencies": cryptocurrencies,

        "loss_amount_usd": loss,

        "demanded_amount_usd": None
    }

    results.append(record)

# ======================================================
# Save
# ======================================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4, ensure_ascii=False)

print(f"Saved {len(results)} rule-based records.")