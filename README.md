# ScamPipeline

ScamPipeline collects, processes, and extracts scam reports.

Repository structure (key parts):
- `ScamIntel/` — main dataset, docs, notebooks, and source code
  - `data/` — raw and processed data
  - `docs/` — codebook and methodology
  - `notebooks/` — evaluation and ingestion notebooks
  - `src/` — ingestion, extraction, and database scripts

Quick start
1. Create and activate a virtual environment (macOS):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r ScamIntel/requirements.txt
```

2. Run scripts in `ScamIntel/src/` as needed (see `docs/` for details).

Contributing
- Please open issues or PRs on GitHub. This repo uses `main` as the default branch.

Repository URL: https://github.com/leena31/ScamPipeline
