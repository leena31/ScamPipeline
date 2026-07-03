# Variable Codebook & Measurement Scales

| Variable Name | JSON Data Type | Measurement Scale | Multiple Values Allowed? | Encoding Rule / Definition |
| :--- | :--- | :--- | :--- | :--- |
| `case_id` | String | Identifier | No | Unique identifier assigned to each DFPI complaint. If the source dataset does not provide an identifier, generate a sequential identifier (e.g., DFPI-0001). |
| `complaint_text` | String | Unstructured Text | No | The exact, raw, unedited narrative description text. |
| `reported_scam_type`| String | Nominal | No | The raw original scam category or label provided by the DFPI input metadata. |
| `scam_types` | Array of Strings | Nominal (Multi-label) | Yes | Select all core scam categories explicitly supported by the text from taxonomy.md A. Scam Types |
| `other_scam_types` | Array of Strings | Nominal (Multi-label) | Yes | Capture secondary/specific scam labels from the source that are *absent* from taxonomy.md A. Scam Types. |
| `channels` | Array of Strings | Nominal (Multi-label) | Yes | Extract every communication platform explicitly mentioned in the narrative. |
| `tactics` | Array of Strings | Nominal (Multi-label) | Yes | Extract every scam behavioral tactic explicitly described in the narrative. |
| `domains` | Array of Strings | Nominal | Yes | Extract all website URLs or domain strings explicitly listed in the text. |
| `wallet_addresses` | Array of Strings | Nominal | Yes | Extract all unique cryptocurrency wallet string addresses explicitly mentioned. |
| `cryptocurrencies` | Array of Strings | Nominal | Yes | Extract all cryptocurrencies explicitly named in the text. |
| `loss_amount_usd` | Number or `null` | Ratio | No | Extract the total financial loss reported by the victim in USD. If no loss amount is reported, return null. |
| `demanded_amount_usd`| Number or `null` | Ratio | No | Extract the USD amount explicitly demanded by the scammer as an additional payment (e.g., taxes, certification fees, security deposits) if a numeric value is provided. Otherwise return null. |