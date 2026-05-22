# Thesis context (source of truth)

Update this file when sample size, analysis, or methods change. Draft chapters should match these facts.

## Metadata

- **Title:** Chat-Based Communication Profiling for Football Coaching Support
- **Author:** Dimitrios Katsoridas
- **Supervisor:** Maksims Kornevs
- **Reviewer:** Jonas Willén
- **Examiner:** Sebastiaan Meijer
- **School:** School of Engineering Sciences in Chemistry, Biotechnology and Health (KTH)
- **Program:** Master's Sports Technology
- **Language:** English (Swedish abstract required separately)
- **TRITA series:** CBH-GRU-2026 (confirm with supervisor)

## Research framing

- **Type:** Exploratory feasibility pilot — not confirmatory validation
- **Not:** Clinical diagnosis, hiring/selection tool, replacement for sport psychologist
- **LLM role:** Transcript-only interface + structured judgment — **not** Big Five scorer during chat
- **Ground truth:** BFI-2-S self-report domain means (1–5)
- **Primary stats:** Spearman and Pearson (matched domains); Kendall tau as secondary
- **Not run:** LIWC/Pennebaker pipeline, embedding regression, Gemini (quota), participant-level CV

## Research questions (draft — refine with supervisor)

1. Can a short structured chatbot interview collect usable communication-relevant language from football players?
2. Do offline LLM-inferred Big Five domain scores (from transcripts only) show descriptive alignment with BFI-2-S domain scores?
3. (Exploratory) Does alignment differ when participants provide longer user text (>100 words)?

## Sample (current export)

- **N = 15** completed sessions (chat + BFI-2-S + `user_traits`)
- **Completion rate:** 15/15 (100%) for analysis cohort
- **User word count:** M ≈ 107, SD ≈ 56, range 40–200 (from `descriptives_summary.csv`)
- **Recruitment:** Coach-mediated (Umeå FC, AIK FC, AEK FC) + peer-mediated; adults 18+, team sport, English; competitive level recorded post hoc
- **Platform analytics:** 138 sessions opened (76 SE, 43 GR; 125 mobile); **analysis N = 15** complete exports (BFI + transcript + traits); 12 amateur, 3 semi-professional
- **Ethics:** No Etikprövningsmyndigheten review (low-risk KTH thesis); GDPR Art. 6(1)(a) consent; supervisor = data controller; 60-day retention post-submission; coach–athlete confidentiality stated in consent + chat opening

## System architecture (one paragraph each)

### Lovable frontend (`athlete-chat-profile.lovable.app`)

- Consent/demographics, BFI-2-S questionnaire, multi-turn chat UI
- Calls Azure backend with API key; stores transcript and BFI in session export

### FastAPI backend (`athlete-chatbot`, Azure)

- `athlete_chatbot_v1`: GPT-4o via LangChain
- Process blocks: classify → moderate → extract six communication fields → next question
- **No BFI data** in `chatbot_state` or prompts
- Six coaching communication themes (scenario-based), not direct Big Five items

### Offline analysis (`analysis/`)

- `judge_big_five.py`: transcript-only LLM Big Five judgment (3 runs, averaged)
- `correlate_bfi.py`: Pearson/Spearman vs BFI
- `correlate_subgroup.py`, `export_thesis_supplements.py`: supplementary tables/figures

## Instruments

- **BFI-2-S:** 30 items, five domain means — ground truth only in correlation step
- **Chatbot:** Six themes (preparation, pressure, openness to methods, reflection, conflict, leadership)
- **LLM judge model:** `gpt-4o` (same family as live chatbot)
- **Judge scale:** Integer 1–5 + confidence + evidence per domain

## Main results (N = 15) — matched domain

| Domain | Spearman ρ | p | Pearson r | p |
|--------|------------|---|-----------|---|
| Open-mindedness | +.24 | .38 | +.26 | .36 |
| Extraversion | +.21 | .44 | +.13 | .65 |
| Agreeableness | +.19 | .50 | +.23 | .40 |
| Conscientiousness | +.18 | .53 | −.04 | .90 |
| Negative emotionality | −.12 | .66 | −.10 | .72 |

**None significant at α = .05.** Report as exploratory effect sizes; bootstrap CIs are wide (see `correlation_report_with_ci_main.json`).

## Descriptive means (N = 15) — BFI vs LLM judge

| Domain | BFI M | LLM M | Δ (LLM − BFI) |
|--------|-------|-------|----------------|
| Extraversion | 3.39 | 3.33 | −0.06 |
| Agreeableness | 3.90 | 3.53 | −0.37 |
| Conscientiousness | 3.74 | 3.13 | −0.61 |
| Negative emotionality | 2.48 | 2.87 | +0.39 |
| Open-mindedness | 3.64 | 4.13 | +0.49 |

Means show systematic judge bias; **correlation** measures rank alignment across participants.

## Exploratory subgroup (user words > 100, n = 7)

| Domain | Spearman ρ | p |
|--------|------------|---|
| Open-mindedness | +.76 | .05 |
| Extraversion | +.43 | .33 |
| Agreeableness | +.08 | .87 |
| Conscientiousness | .00 | 1.00 |
| Negative emotionality | −.26 | .57 |

Post-hoc rule; interpret cautiously. Do not replace main N = 15 analysis.

## Figures (analysis/output → thesis/figures)

| File | Use in |
|------|--------|
| `bfi_llm_correlation.png` | Paper Results — main scatter |
| `bfi_llm_correlation_words_gt100.png` | Paper Results or appendix — subgroup |
| `correlation_bars_main.png` | Paper Results — Spearman bar chart |
| `correlation_heatmap_kendall.png` | Paper Methods/Results — cross-trait Kendall |

## Limitations (bullet list for Discussion)

- Small N (pilot)
- Short user responses (many <100 words)
- Single sport/context (football)
- LLM judge variability; integer scale vs float BFI means
- Session timestamps unreliable for duration (do not report completion time from CSV)
- No coach feedback yet [TODO if collected]

## Coach feedback

- [TODO: 1–3 coaches, method, main themes]

## Keywords (English)

Coach–athlete communication, football, chatbot, Big Five, BFI-2-S, natural language processing, large language models, communication profiling

## Swedish abstract

- [TODO: translate after English abstract is final]
