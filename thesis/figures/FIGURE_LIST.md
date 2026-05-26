# Figure list

Each figure has a copy-paste caption underneath the source-file table. Mobile app screenshots use one sentence; others use at most two sentences. Result figures explicitly state whether they use the main sample (N = 15) or the post-hoc subgroup (n = 7, user word count > 100).

## Source files

### Background (paper Section II)

| ID | Source file | Section |
|----|-------------|---------|
| Fig. 8 | `fig8_fan_et_al.svg` | II.D |

### Methods (paper Section III)

| ID | Source file | Section |
|----|-------------|---------|
| Fig. 1 | `fig1_participant_flow.svg` | III.B |
| Fig. 2 | `fig2_backend_simplified.svg` | III.C |
| Fig. 3 | [TODO: simple pipeline diagram] | III.G |

### Results (paper Section IV)

| ID | Source file | Section |
|----|-------------|---------|
| Fig. 4 | `bfi_llm_correlation.png` | IV.C |
| Fig. 5 | `correlation_bars_main.png` | IV.C |
| Fig. 6 | `correlation_heatmap_kendall.png` | IV.D |
| Fig. 7 | `bfi_llm_correlation_words_gt100.png` | IV.D |

### Appendices

| ID | Source |
|----|--------|
| Fig. B.1 | `figB1_backend_full.svg` |
| Fig. C.1–C.5 | Five mobile UI screenshots |

## Tables (for reference)

| ID | Content | Section |
|----|---------|---------|
| Table 1 | BFI vs LLM descriptives | IV.B |
| Table 2 | Matched-domain correlations (N = 15) | IV.C |
| Table 3 | Subgroup correlations (n = 7) | IV.D |
| Table 4 | Six chatbot scenarios | III.C |
| Table 5 | BFI-2-S item sets | III.D |
| Table 6 | LLM judge JSON fields | III.F |

---

## Copy-paste captions

Paste each caption directly underneath its figure in Word.

### Background

**Figure 8.** Fan et al. — similar but larger validation study. Main sample of 1,444 U.S. undergraduates completed the self-report IPIP-300 and an AI chatbot interaction (~20–30 min); a subsample (n = 407) added GPA and peer ratings, and an additional sample (n = 61) provided test–retest data. Machine-inferred personality scores showed acceptable reliability, a comparable factor structure to IPIP-300, and good convergent (r ≈ .48) but weaker discriminant (r ≈ .35) validity.

### Methods

**Figure 1.** Participant flow in the Field Echo web app, from informed consent through demographics, the BFI-2-S questionnaire, and the six-scenario chatbot interview to the data export. The order was fixed so that questionnaire scores were never sent to the live chatbot.

**Figure 2.** Simplified per-message logic of `AthleteChatbotV1`. After a moderation pre-check and intent classification, sufficient answers update one of six communication fields and advance to the next scenario, while insufficient answers loop back with a clarifying prompt.

**Figure 3.** Offline analysis pipeline. Exported sessions (`sessions.csv`) are scored three times by a transcript-only GPT-4o judge, then matched against BFI-2-S domain means to produce Tables 1–3 and Figures 4–7.

### Results

**Figure 4.** BFI-2-S domain means (x-axis) versus offline LLM judge scores (y-axis) for each Big Five domain in the **main sample (N = 15, all complete cases)**. One point per participant per domain.

**Figure 5.** Matched-domain Spearman ρ between BFI-2-S and LLM judge scores in the **main sample (N = 15, all complete cases)**. Values range from −.12 to .24 and none reach significance at α = .05.

**Figure 6.** Kendall τ across all 25 BFI × LLM domain pairings for the **main sample (N = 15)**. The diagonal corresponds to the matched correlations in Table 2; off-diagonal cells are exploratory only.

**Figure 7.** BFI-2-S versus LLM judge scatter for the **post-hoc subgroup with more than 100 user words (n = 7 of 15)**. Compared with Figure 4 (N = 15), open-mindedness shows a noticeably stronger pattern (ρ = .76, p = .05), but estimates remain unstable at this sample size.

### Appendix B — Backend

**Figure B.1.** Complete `AthleteChatbotV1` process-block chain with the exact node names used in code (`HumanMessageClassifier`, `UserTraitsExtractor`, `CompletionCheckProcessBlock`, `CompletionProcessBlock`, `QuestionProcessBlock`, `LastSystemMessageGenerator`). Source: `app/chatbots/athlete/chatbot.py`.

### Appendix C — Mobile UI screenshots

**Figure C.1.** Consent screen of the Field Echo mobile web app, shown before any data are stored.

**Figure C.2.** Demographics and context fields (sport, age range, competitive level, optional team name).

**Figure C.3.** BFI-2-S questionnaire screen with the 30 items on a 1–5 agreement scale.

**Figure C.4.** Chatbot interview screen during one of the six football scenarios.

**Figure C.5.** Completion screen confirming that the session was saved.
