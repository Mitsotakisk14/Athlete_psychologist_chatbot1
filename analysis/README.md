# Thesis analysis

Offline statistics for the chat-based communication profiling pilot.

## Design (scientific separation)

| Artifact | Role |
|----------|------|
| `transcript` (user answers) | **Only** input to `judge_big_five_from_transcript()` |
| `bfi_scores` | **Ground truth** — used only in `correlate_bfi.py` |
| `user_traits` | Coaching profile from live chatbot — not used for BFI judgment |
| `llm_big_five_judgment` | Exploratory machine-judged estimates (not clinical/diagnostic) |

The live FastAPI chatbot never receives BFI data in `chatbot_state`.

## Data

```
analysis/data/sessions.csv
```

Semicolon-delimited Lovable export. Raw CSV is gitignored (GDPR).

## Setup

```bash
pip install -r analysis/requirements-analysis.txt
```

Requires `OPENAI_API_KEY` in project root `.env` (same as backend).

## Step 1 — Sanity check (transcript only)

```bash
python analysis/sanity_check.py
python analysis/sanity_check.py --show-bfi
```

`--show-bfi` prints BFI columns for researcher audit only.

## Step 2 — Judge + correlate

```bash
python analysis/run_llm_inference.py
```

Runs GPT-4o (3× per participant) on **transcript only**, then Spearman/Pearson vs BFI-2-S.

```bash
python analysis/run_llm_inference.py --skip-judge
```

Re-run correlation/plots from existing `output/judgments.jsonl`.

## Outputs (gitignored)

- `output/judgments.jsonl` — per-session LLM judgments + stored `bfi_scores` for correlation
- `output/correlation_report.json`
- `output/results.csv` — long format for appendix
- `output/bfi_llm_correlation.png`
