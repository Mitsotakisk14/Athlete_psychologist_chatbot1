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
analysis/data/minorsessions.csv   # optional under-18 exploratory set (not main N)
```

Semicolon-delimited Lovable export. Raw CSV is gitignored (GDPR).

Optional paths:

```bash
python analysis/sanity_check.py --data analysis/data/minorsessions.csv
python analysis/run_llm_inference.py --data analysis/data/minorsessions.csv --output-dir analysis/output_minors --n-runs 1 --no-plot
```

Writes to `analysis/output_minors/` so adult `analysis/output/` is not overwritten.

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

## Step 3 — Subgroup by word count (no API)

Reuses `output/judgments.jsonl`; does **not** overwrite main correlation files.

```bash
python analysis/correlate_subgroup.py --min-words 100 --compare-all
```

Writes separate files, e.g. `correlation_report_words_gt100.json`, `results_words_gt100.csv`, `bfi_llm_correlation_words_gt100.png`.

## Step 4 — Thesis supplements (no API, new files only)

```bash
python analysis/export_thesis_supplements.py --include-subgroup
```

Creates:

- `descriptives_summary.json` / `.csv` — BFI, LLM, word count, completion time
- `bfi_llm_means_sd.png` — grouped BFI vs LLM means with SD error bars (paper Fig. 4)
- `bfi_llm_raw_points.png` — paired raw points with mean marks (optional App. D)
- `correlation_report_with_ci_main.json` — Pearson, Spearman, Kendall + bootstrap 95% CIs
- `correlation_bars_main.png` — Spearman rho per trait
- `kendall_cross_trait_main.json` — 5×5 cross-trait Kendall table
- `correlation_heatmap_kendall.png` — heatmap of cross-trait Kendall tau
- With `--include-subgroup`: same bundle with `words_gt100` suffix

Does **not** overwrite `correlation_report.json` or `judgments.jsonl`.

## Outputs (gitignored)

- `output/judgments.jsonl` — per-session LLM judgments + stored `bfi_scores` for correlation
- `output/correlation_report.json` — main sample
- `output/results.csv` — long format for appendix
- `output/bfi_llm_correlation.png`
- `output/bfi_llm_means_sd.png`
- `output/correlation_report_words_gt*.json` — exploratory subgroups
