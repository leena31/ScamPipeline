# JSON Output Schema

Each processed record must fit perfectly into the following structural payload:

```json
{
  "case_id": "",
  "complaint_text": "",
  "reported_scam_type": "",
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