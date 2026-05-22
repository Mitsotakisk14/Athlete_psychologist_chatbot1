# III. Materials and Methods

<!-- Target: ~1,800 words total · drafted from CONTEXT.md, analysis pipeline, and Context/Chatbot_Questionnaire.md -->

## A. Study Design and Participants

The study used a within-participants exploratory design. Each participant completed the BFI-2-S and the chatbot interview in one session; offline analysis then compared transcript-only LLM judgments with BFI domain scores. The aim was feasibility and descriptive alignment, not confirmatory hypothesis testing or clinical classification.

**Ethics and regulatory framing.** The project was conducted as a master’s thesis at KTH Royal Institute of Technology. It involved no medical intervention, no physiological measurement, no minors, and no processing of special categories of personal data under Article 9 GDPR. It therefore did not require review by the Swedish Ethical Review Authority (Etikprövningsmyndigheten). The study was handled under KTH’s internal guidelines for low-risk observational student research and registered with the thesis supervisor as the data controller of record. Processing followed GDPR principles (lawfulness, data minimisation, purpose limitation, storage limitation, and participant control). The lawful basis was explicit consent (Art. 6(1)(a) GDPR), obtained before any data were stored.

**Consent.** Participants entered through a landing page that routed to a consent screen before any collection. The screen used plain language and stated: (i) study purpose; (ii) data collected—BFI-2-S responses, verbatim chat text, and context fields (sport, age range, competitive level, optional team name); (iii) storage on EU-based servers (Lovable Cloud); (iv) retention (deletion within 60 days of thesis submission); (v) access limited to the researcher; and (vi) withdrawal via direct email without justification. No legal name was required; an optional email at the end was only for participants who requested a follow-up summary. The “Start interview” control stayed disabled until the consent checkbox was ticked, so sessions could not start without affirmative consent.

Because several chat scenarios invite reflection on coach–athlete communication, the consent screen and the chatbot opening turn stated that raw responses would not be shared with coaches and that any aggregated insights would not be attributable to individuals. This was included to reduce reluctance to describe friction or preferences honestly.

**Recruitment and inclusion.** Recruitment was non-anonymous at the channel level but anonymous in stored records: the researcher knew which outreach channel had been used, but database rows were not linkable to named individuals. Two channels were used: (1) coach-mediated—coaches at participating clubs introduced the study and shared the link in team channels; and (2) peer-mediated—direct outreach to players known to the researcher, some of whom forwarded the link to teammates. Participating clubs included Umeå FC and AIK FC (Sweden), AEK FC (Greece), and a small number of former university-league players in both countries. Platform analytics reflected this spread (e.g., many sessions on mobile devices via social or messaging links).

Inclusion criteria were permissive for the pilot: age 18+, currently or recently active in team sport, able to complete consent and the study in English. Competitive level was recorded for post-hoc description rather than as a gate. Exclusion was practical (non-consent, incomplete session) rather than trait-based.

**Analysis sample.** A larger number of sessions were opened in the web app (138 in platform analytics: 76 from Sweden, 43 from Greece, 125 on mobile). The statistical analysis used **N = 15** sessions that included complete BFI-2-S scores, full chat transcripts, and exported backend trait summaries—the completeness criterion for the correlation pipeline described in Sections F–G. Among these 15, twelve were amateur and three semi-professional athletes.

## B. Web Application, Procedure, and Programming Environment

**Study procedure.** Data collection used the Field Echo web application (React/Lovable frontend; `athlete-chat-profile.lovable.app`). The flow was linear: informed consent and demographics, BFI-2-S, then the chatbot interview. Figure 1 (Methods) summarises this participant journey in one screen; full mobile UI screenshots for each step are in **Appendix C**. Completed session records—transcript, BFI domain scores, and six backend communication fields—were exported to CSV for offline analysis (`analysis/data/sessions.csv`). Questionnaire scores were not sent to the chat API.

During the live interview, the frontend called an Azure-hosted FastAPI service (`athlete-chatbot`) with an API key. The backend ran `AthleteChatbotV1` (GPT-4o via LangChain). Typical sessions produced approximately four to seven user messages across six scenario prompts (Section C).

**Programming environment.** Development used Visual Studio Code on Windows. The live chatbot service runs in a Python virtual environment (`env/`) with FastAPI, Uvicorn, LangChain, and `langchain-openai` (pinned in `requirements.txt` at the repository root). Offline analysis uses a separate environment and dependency set (`analysis/requirements-analysis.txt`) so thesis statistics do not share package versions with the production API.

Analysis was implemented in Python 3 with: `openai` (GPT-4o judge calls), `python-dotenv` (API keys from `.env`), `numpy` and `scipy` (correlations and bootstrap resampling), and `matplotlib` (figures). Scripts live under `analysis/`: `run_llm_inference.py` orchestrates judging and correlation; `judge_big_five.py`, `correlate_bfi.py`, `correlate_subgroup.py`, and `export_thesis_supplements.py` implement the steps in Sections F–G. Outputs are written to `analysis/output/` (figures, JSON reports, `judgments.jsonl`). Installed analysis packages can be reproduced with `pip install -r analysis/requirements-analysis.txt`.

## C. Chatbot Interview Design

The interview was developed in iterative pilots: an early coach-facing profile with overlapping feedback/trust questions was narrowed to six scenario-based prompts, each mapped mainly to one BFI-2-S domain (Table 4). Questions use hypothetical football situations rather than direct trait labels (e.g., “Are you organized?”) to reduce overlap with the self-report instrument and to elicit natural language for later text analysis.

During chat, the LLM acted as a structured interviewer and field extractor, not as a Big Five scorer. After each user message, the backend classified the message, applied content moderation when needed, extracted six communication-oriented fields (`user_traits`), and selected the next scripted scenario until all fields were populated. A process-block diagram is provided in **Appendix B** (moderation and first-message branches omitted for clarity).

**Table 4.** Chatbot scenarios, backend field names, and primary BFI-2-S domain targets.

| # | Theme (summary) | Backend field | Primary domain |
|---|-----------------|---------------|----------------|
| 1 | Match-week preparation and coach expectations | `preparation_and_responsibility_style` | Conscientiousness |
| 2 | Costly mistake and strong coach reaction | `emotional_response_to_pressure` | Negative emotionality |
| 3 | Unfamiliar role, method, or tactic | `openness_to_new_coaching_methods` | Open-mindedness |
| 4 | Post-session reflection vs. moving on | `tactical_reflection_and_learning_style` | Open-mindedness |
| 5 | Disagreement with coach or teammate | `conflict_and_trust_style` | Agreeableness |
| 6 | Team struggling—speak up vs. quiet focus | `leadership_and_visibility_preference` | Extraversion |

Verbatim participant-facing wording for all six prompts is given in **Appendix A**. Light example phrases in some prompts (e.g., wanting an explanation before trying a new method) were included to reduce very short answers, not to force multiple-choice responses.

Lexical (LIWC) features were not computed in the reported pipeline (Section E).

## D. BFI-2-S Questionnaire and Scoring

The BFI-2-S comprises 30 statements rated from 1 (disagree strongly) to 5 (agree strongly) [CITE: bfi-2-s-manual-or-validation]. The web application collected one response per item; domain scores were computed in the frontend before export. Construct definitions and validation evidence are reviewed in Background (Section II.B); here only the operational scoring used in this study is described.

**Reverse-keyed items.** Fifteen items are reverse-keyed in the manual. Before domain aggregation, those responses were transformed as \(s' = 6 - s\) on the 1–5 scale (equivalent to recoding 1↔5, 2↔4, keeping 3 fixed). Reverse-keyed item numbers: 1, 3, 7, 8, 10, 14, 17, 19, 20, 21, 24, 26, 27, 28, 30.

**Domain assignment and formula.** Each of the five domains is the arithmetic mean of six items after reversal:

\[
\text{BFI}_d = \frac{1}{6}\sum_{i \in I_d} s_i'
\]

where \(I_d\) is the item set for domain \(d\). Table 5 lists item membership (R = reverse-keyed before averaging).

**Table 5.** BFI-2-S domain item sets (item numbers).

| Domain | Items |
|--------|-------|
| Extraversion | 1R, 6, 11, 16, 21R, 26R |
| Agreeableness | 2, 7R, 12, 17R, 22, 27R |
| Conscientiousness | 3R, 8R, 13, 18, 23, 28R |
| Negative emotionality | 4, 9, 14R, 19R, 24R, 29 |
| Open-mindedness | 5, 10R, 15, 20R, 25, 30R |

Exported session data store these five continuous domain means as `bfi_scores` (JSON). They were used only in offline correlation analysis (Section G), never as input to the live chatbot or the transcript-only judge.

## E. Transcript Metrics

For each session, user-authored words in the chat transcript were counted (assistant and system text excluded) to describe response volume. This metric was used descriptively in Results and to define the exploratory subgroup with more than 100 user words. No LIWC or other dictionary-based lexical features were computed for the main reported analyses.

## F. Offline LLM Judge (Transcript-Only)

Big Five estimates for validation were produced only in offline analysis (`analysis/judge_big_five.py`). Inputs were restricted to the chat transcript: athlete `user` messages were formatted with scenario labels; assistant prompts and any `bfi_scores` or `user_traits` fields were excluded by code path and system-prompt rules.

**Model and call settings.** Each judgment used the OpenAI Chat Completions API with model `gpt-4o`, `temperature = 0.3`, and `response_format` set to JSON. The system prompt defines five domains, a 1–5 rubric (1 = very low trait evidence in text, 5 = very high), trait-specific guidance, and instructions to return low confidence and score 3 when evidence is weak.

**Per-run output schema.** Each API call returned one JSON object with key `llm_big_five_judgment`. For every domain \(d\):

| Field | Type | Role |
|-------|------|------|
| `score` | integer 1–5 | Trait level inferred from athlete wording |
| `confidence` | low / medium / high | Judge certainty |
| `evidence` | string | Short quote or paraphrase from the athlete |

**Aggregation across runs.** For each participant, \(n_{\text{runs}} = 3\) independent completions were executed. Let \(s_{d,r}\) be the integer score for domain \(d\) in run \(r\). The stored score was:

\[
\bar{s}_d = \frac{1}{n_{\text{runs}}}\sum_{r=1}^{n_{\text{runs}}} s_{d,r}, \qquad
\text{LLM}_d = \mathrm{round}\bigl(\mathrm{clip}(\bar{s}_d,\, 1,\, 5)\bigr)
\]

Confidence for the aggregated record was the **minimum** across runs (conservative). Evidence text was taken from the run whose \(s_{d,r}\) was closest to \(\bar{s}_d\). The raw mean \(\bar{s}_d\) was also logged as `score_mean_raw` for auditing.

Records were appended to `analysis/output/judgments.jsonl` (one line per session, BFI scores attached only for correlation, not shown to the judge). This step is exploratory machine judgment for comparison with self-report, not clinical diagnosis.

## G. Statistical Analysis

All inferential statistics were computed in Python (`scipy.stats`) on the N = 15 complete-case judgments. For each Big Five domain \(d\), let \(x_i = \text{BFI}_{d,i}\) and \(y_i = \text{LLM}_{d,i}\) for participant \(i\).

**Matched-domain correlations (primary).** Main outcomes were Spearman’s rank correlation \(\rho_d\) and Pearson’s product-moment correlation \(r_d\) between \(x\) and \(y\) on the same domain. Spearman assesses monotonic rank agreement; Pearson assesses linear agreement. Two-tailed p-values are reported descriptively; no multiple-comparison correction was applied (exploratory pilot).

**Bootstrap confidence intervals.** For each domain, 95% percentile bootstrap CIs for \(\rho_d\) and \(r_d\) were estimated with 5,000 resamples (sampling participants with replacement, fixed seed for reproducibility). Resamples with fewer than three unique pairs were skipped; if fewer than 100 successful bootstrap statistics were obtained, CIs were left undefined (`export_thesis_supplements.py`).

**Cross-trait matrix (secondary).** Kendall’s \(\tau\) was computed for every BFI domain × LLM domain pair (25 cells, N = 15) to visualise off-diagonal patterns (Figure 4). This is supplementary to the matched-domain analysis in Results (Section C).

**Post-hoc subgroup.** After inspecting user word counts (Section E), matched-domain Spearman correlations were repeated for participants with more than 100 user words (n = 7). The rule was not pre-registered.

**Pipeline.** `run_llm_inference.py` loads `sessions.csv`, runs the judge when needed, calls `correlate_bfi.py` for matched-domain tables, and generates scatter plots. `correlate_subgroup.py` applies the word-count filter. `export_thesis_supplements.py` adds descriptives, bootstrap CIs, bar charts, and Kendall heatmaps. Numerical outputs cited in Results are from `analysis/output/`.
