# Methodology

## Overview

This project develops an AI-powered fraud intelligence pipeline that converts unstructured cryptocurrency scam complaints from the California Department of Financial Protection and Innovation (DFPI) into structured fraud intelligence records.

The pipeline consists of six stages:

1. Data ingestion
2. Information extraction
3. Output validation
4. Extraction evaluation
5. Statistical analysis
6. Fraud intelligence platform

---

## 1. Data Ingestion

Scam complaints are collected from the DFPI Crypto Scam Tracker. Each complaint contains a case identifier, DFPI scam category, and complaint narrative. The original narrative is preserved as the source text throughout the pipeline.

---

## 2. Information Extraction

Unstructured complaint narratives are transformed into structured JSON records using a predefined taxonomy, codebook, and schema.

The extracted attributes include:

- scam types
- communication channels
- scam tactics
- domains
- wallet addresses
- cryptocurrencies
- financial loss
- demanded payment amount

Two extraction approaches are implemented:

- **Rule-based extraction:** keyword matching, regular expressions, and lookup dictionaries.
- **LLM-based extraction:** prompt-guided extraction constrained by the taxonomy and JSON schema.

---

## 3. Output Validation

All extracted records are validated to ensure:

- valid JSON format
- required fields
- correct data types
- valid taxonomy labels
- schema compliance

---

## 4. Extraction Evaluation

A manually verified gold-standard dataset of 50 complaints is used to evaluate both extraction approaches.

For categorical attributes (e.g., scam types, channels, tactics, domains, wallets, and cryptocurrencies), extraction quality is measured using:

- Precision
- Recall
- Micro-averaged F1-score

Numeric fields (financial loss and demanded amount) are evaluated using exact-match accuracy.

---

## 5. Statistical Analysis

The best-performing extractor is applied to the complete dataset.

The resulting structured data are analyzed using:

- frequency analysis
- co-occurrence analysis
- contingency tables
- Chi-square or Fisher's Exact tests
- financial loss analysis

These analyses identify recurring fraud characteristics and relationships within the dataset.

---

## 6. Fraud Intelligence Platform-- NOT YET IMPLEMENTED 

The final dataset is integrated into a fraud intelligence platform consisting of:

- SQLite database
- semantic embeddings
- vector database
- Retrieval-Augmented Generation (RAG)
- semantic search
- interactive dashboard

---

## Summary

The proposed methodology combines rule-based and LLM-based information extraction, gold-standard evaluation, statistical analysis, and AI-powered search to transform unstructured scam complaints into actionable fraud intelligence.