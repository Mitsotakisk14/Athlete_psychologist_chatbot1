# Thesis skeleton (wrapper)

**Chat-Based Communication Profiling for Football Coaching Support**  
Dimitrios Katsoridas · Master's Sports Technology · **English**

> **Targets:** Chapters 1–5 ≈ 3,000 words · Appended paper ≈ 6,000 words  
> See `draft/` for working chapters · See `CONTEXT.md` for numbers

---

## Front matter → `draft/00_front_matter.md` (~500 words)

- [ ] Abstract (English) ~200 words
- [ ] Sammanfattning (Swedish) ~200 words
- [ ] Keywords (EN) / Nyckelord (SV)
- [ ] Acknowledgments
- [ ] Table of contents (generated from Word template)

---

## Chapter 1 — Introduction → `draft/01_introduction.md` (~600 words)

- [ ] Coach–athlete communication and performance context
- [ ] Practical gap: questionnaires vs psychologist access in academies
- [ ] Opportunity: short structured chat + NLP / LLM
- [ ] Research gap: football-specific pilot, alignment with BFI-2-S unclear
- [ ] Aim of the thesis
- [ ] Research questions (from `CONTEXT.md`)
- [ ] Contributions: (1) scenario chat instrument + web stack, (2) offline LLM judge pipeline, (3) pilot correlation results
- [ ] Scope and limitations (feasibility, non-clinical)
- [ ] Thesis structure (Ch 1–5 + appended paper)

---

## Chapter 2 — Background → `draft/02_background.md` (~500 words)

Keep shorter than the paper background; point to appended paper for detail.

- [ ] Coach–athlete communication in football
- [ ] Big Five and BFI-2-S as benchmark
- [ ] Language and personality inference (brief)
- [ ] Chatbots and LLMs in personality research
- [ ] LLM as data-collection interface vs direct personality scorer

---

## Chapter 3 — Research Methodology → `draft/03_methodology.md` (~900 words)

### 3.1 Design of Research Questions

- [ ] How RQs follow from practice and literature
- [ ] Exploratory pilot design; no hypothesis testing claim

### 3.2 Background Framework

- [ ] Pipeline diagram (player → BFI-2-S → chat → transcript → LLM judge → correlations)
- [ ] Separation: BFI = ground truth; LLM = transcript-only estimate
- [ ] Six chat themes mapped to Big Five domains (conceptual, not scored in chat)

### 3.3 Methodology

- [ ] Participants and procedure [TODO recruitment]
- [ ] Lovable web app (BFI + chat order) [TODO]
- [ ] FastAPI chatbot (`gpt-4o`, moderation, six fields)
- [ ] Offline LLM judge (`judge_big_five.py`, 3 runs, `gpt-4o`)
- [ ] Statistical analysis: descriptives, Pearson, Spearman, Kendall (secondary), bootstrap CIs, post-hoc subgroup >100 words
- [ ] Ethics and data handling
- [ ] What was not done (LIWC, Gemini, regression/CV)

---

## Chapter 4 — Summary of Article → `draft/04_summary_of_article.md` (~800 words)

Summarize the appended paper; do not duplicate full text.

### 4.1 Results

- [ ] Sample and completion
- [ ] Descriptive table (BFI vs LLM means; word counts)
- [ ] Main correlations N = 15 (no significant; largest ρ open-mindedness)
- [ ] Exploratory subgroup n = 7
- [ ] Reference key figures

### 4.2 Discussion

- [ ] Feasibility of data collection
- [ ] Weak alignment → short text, small N, method limits
- [ ] Longer-text subgroup hint
- [ ] Coaching implications (tentative)
- [ ] Future work: larger N, longer interviews, coach feedback, optional second model

---

## Chapter 5 — Fulfillment of Learning Outcomes → `draft/05_learning_outcomes.md` (~700 words)

### 5.1 Scientific Knowledge and Methodology

- [ ] Big Five, communication research, NLP/chatbot literature, pilot design

### 5.2 Systematic Information Gathering

- [ ] Literature search; BFI-2-S choice; technical docs; pilot iteration

### 5.3 Handling Complex Questions

- [ ] Interdisciplinary integration; LLM interface vs validation; small-N limits

### 5.4 Planning and Execution

- [ ] Backend, Lovable, study execution, analysis pipeline

### 5.5 Clear Communication and Argumentation

- [ ] Thesis + paper; non-technical summary for coaches

### 5.6 Scientific, Social, and Ethical Assessments

- [ ] Consent, GDPR, no diagnosis, no selection use, bias

### 5.7 Research and Development Readiness

- [ ] Deployable prototype; path to club pilot

---

## Chapter 6 — Appended Paper → `draft/paper/`

Full article ~6,000 words — see `draft/paper/PAPER_SKELETON.md`

---

## Submission checklist

- [ ] Word counts within limits (`THESIS_WORD_COUNT.md`)
- [ ] All `[TODO]` and `[CITE: …]` resolved
- [ ] Figures in Word with captions from `figures/FIGURE_LIST.md`
- [ ] Swedish abstract included
- [ ] Supervisor review
