# III. Materials and Methods

<!-- Target: ~1,800 words total · drafted from CONTEXT.md, analysis pipeline, and Context/Chatbot_Questionnaire.md -->

## A. Study Design and Participants

The study used a within-participants exploratory design. Each participant completed the BFI-2-S and the chatbot interview in one session; offline analysis then compared transcript-only LLM judgments with BFI domain scores. The aim was feasibility and descriptive alignment, not confirmatory hypothesis testing or clinical classification.

<!-- EDIT 1 · §A Ethics: merged 5 sentences into 3, added "As a result… instead…" connectors. -->
**Ethics and regulatory framework.** The project was conducted as a master’s thesis at KTH Royal Institute of Technology and involved no medical intervention, no physiological measurement, no minors, and no processing of special categories of personal data under Article 9 GDPR. As a result, it did not require review by the Swedish Ethical Review Authority (Etikprövningsmyndigheten); instead, it was handled under KTH’s internal guidelines for low-risk observational student research and registered with the thesis supervisor as the data controller of record. Processing followed GDPR principles (lawfulness, data minimisation, purpose limitation, storage limitation, and participant control), with explicit consent (Art. 6(1)(a) GDPR) as the lawful basis, obtained before any data were stored.

**Consent.** Participants entered through a landing page that routed to a consent screen before any collection. The screen used plain language and stated: (i) study purpose; (ii) data collected—BFI-2-S responses, verbatim chat text, and context fields (sport, age range, competitive level, optional team name); (iii) storage on EU-based servers (Lovable Cloud); (iv) retention (deletion within 60 days of thesis submission); (v) access limited to the researcher; and (vi) withdrawal via direct email without justification. No legal name was required; an optional email at the end was only for participants who requested a follow-up summary. The “Start interview” control stayed disabled until the consent checkbox was ticked, so sessions could not start without affirmative consent.

Because several chat scenarios invite reflection on coach–athlete communication, the consent screen and the chatbot opening turn stated that raw responses would not be shared with coaches and that any aggregated insights would not be attributable to individuals. This was included to reduce reluctance to describe friction or preferences honestly.

<!-- EDIT 2 · §A Recruitment: split into Recruitment + Inclusion sub-heads; tightened club list; added "Consistent with this outreach mix" connector. -->
**Recruitment.** Recruitment was non-anonymous at the channel level but anonymous in stored records: the researcher knew which outreach channel had been used, while database rows were not linkable to named individuals. Two channels were combined: (1) **coach-mediated**, where coaches at participating clubs introduced the study and shared the link in team channels; and (2) **peer-mediated**, with direct outreach to players known to the researcher who often forwarded the link to teammates. Participating clubs were Umeå FC and AIK FC (Sweden) and AEK FC (Greece), supplemented by a small number of former university-league players in both countries. Consistent with this outreach mix, most sessions were opened on mobile devices via social or messaging links.

<!-- EDIT 3 · §A Inclusion: new sub-heading; "deliberately permissive"; one sentence instead of three. -->
**Inclusion.** Inclusion criteria were deliberately permissive for the pilot: age 18+, currently or recently active in a team sport, and able to complete consent and the study in English. Competitive level was recorded for post-hoc description, not as a gate, and exclusion was strictly practical (non-consent or incomplete session) rather than trait-based.

<!-- EDIT 4 · §A Analysis sample: "Many more sessions were opened than completed"; clearer 138 → 15 funnel; "However, only the N = 15…". -->
**Analysis sample.** Many more sessions were opened in the web app than completed: platform analytics recorded **138 opened sessions** (76 from Sweden, 43 from Greece, 125 on mobile). However, the statistical analysis used only the **N = 15** sessions that included complete BFI-2-S scores, full chat transcripts, and exported backend trait summaries—the completeness criterion for the correlation pipeline described in Sections F–G. Of these 15 participants, twelve were amateur and three were semi-professional athletes.

## B. Web Application, Procedure, and Programming Environment

<!-- EDIT 5 · §B Study procedure: removed duplicated "questionnaire scores not sent to API" sentence (kept only once); cleaner Figure 1 lead-in. -->
**Study procedure.** Data collection used the **Field Echo** web application (React/Lovable frontend; `athlete-chat-profile.lovable.app`). The flow was strictly linear: informed consent and demographics, the BFI-2-S, and finally the chatbot interview. This fixed order also served a methodological purpose, since the questionnaire scores were never transmitted to the live chat API. Figure 1 summarises the participant journey on a single screen, while full mobile UI screenshots for each step are provided in **Appendix C**. After completion, each session record—transcript, BFI domain scores, and the six backend communication fields—was exported to CSV for offline analysis (`analysis/data/sessions.csv`).

<!-- EDIT 6 · §B Backend: connected backend + typical session in one paragraph with "and a typical session…". -->
During the live interview, the frontend called an Azure-hosted FastAPI service (`athlete-chatbot`) with an API key. The backend ran `AthleteChatbotV1` (GPT-4o via LangChain), and a typical session produced approximately four to seven user messages spread across the six scenario prompts described in Section C.

<!-- EDIT 7 · §B Programming env: added Cursor; merged duplication; dropped redundant `pip install -r` pointer (path already named); "Within that environment,…" connector. -->
**Programming environment.** Development was carried out in Visual Studio Code and Cursor on Windows. The live chatbot service runs in its own Python virtual environment (`env/`) with FastAPI, Uvicorn, LangChain, and `langchain-openai`, pinned in `requirements.txt` at the repository root. The offline analysis intentionally uses a **separate** environment (`analysis/requirements-analysis.txt`) so that thesis statistics do not share package versions with the production API.

Within that environment, analysis is implemented in Python 3 using `openai` for GPT-4o judge calls, `python-dotenv` for API-key loading, `numpy` and `scipy` for correlations and bootstrap resampling, and `matplotlib` for figures. All scripts live under `analysis/`: `run_llm_inference.py` orchestrates judging and correlation, while `judge_big_five.py`, `correlate_bfi.py`, `correlate_subgroup.py`, and `export_thesis_supplements.py` implement the steps detailed in Sections F–G. Outputs are written to `analysis/output/`.

## C. Chatbot Interview Design

<!-- EDIT 8 · §C Interview design: added "Crucially,…" connector; "feedback and trust" instead of "feedback/trust"; tightened. -->
The interview was developed in iterative pilots: an early coach-facing profile with overlapping feedback and trust questions was gradually narrowed to six scenario-based prompts, each mapped mainly to one BFI-2-S domain (Table 4). Crucially, the questions describe hypothetical football situations rather than direct trait labels (e.g., “Are you organized?”), in order to reduce overlap with the self-report instrument and to elicit natural language for later text analysis.

<!-- EDIT 9 · §C During the live chat: new sub-head; "one of six… repeating this loop until all six fields were populated"; Appendix B vs Figure 2 disambiguated. -->
**During the live chat,** the LLM acted as a structured interviewer and field extractor, not as a Big Five scorer. After each user message, the backend classified the message, applied content moderation when needed, extracted one of six communication-oriented fields (`user_traits`), and selected the next scripted scenario—repeating this loop until all six fields were populated. The complete process-block diagram is provided in **Appendix B** (moderation and first-message branches are omitted from Figure 2 for clarity).

<!-- EDIT 20 · §C: short architectural paragraph for placement underneath Figure 2 in Word. -->
**Architecture of `AthleteChatbotV1`.** Internally, the chatbot is a chain of small **process blocks**, each responsible for one decision (Figure 2). After a content-moderation pre-check, the `HumanMessageClassifier` routes the message along one of two paths. If the answer is *sufficient*, `UserTraitsExtractor` writes one of the six communication fields into the running `user_traits` JSON and `CompletionCheckProcessBlock` decides whether to wrap up (all six fields filled) or to call `QuestionProcessBlock` for the next scenario. If the answer is *insufficient*, `LastSystemMessageGenerator` returns a short clarifying prompt and the same field is re-asked on the next turn. Splitting the per-message logic into named blocks keeps each step independently testable and easy to swap, instead of relying on one monolithic prompt.

**Table 4.** Chatbot scenarios, backend field names, and primary BFI-2-S domain targets.

| # | Theme (summary) | Backend field | Primary domain |
|---|-----------------|---------------|----------------|
| 1 | Match-week preparation and coach expectations | `preparation_and_responsibility_style` | Conscientiousness |
| 2 | Costly mistake and strong coach reaction | `emotional_response_to_pressure` | Negative emotionality |
| 3 | Unfamiliar role, method, or tactic | `openness_to_new_coaching_methods` | Open-mindedness |
| 4 | Post-session reflection vs. moving on | `tactical_reflection_and_learning_style` | Open-mindedness |
| 5 | Disagreement with coach or teammate | `conflict_and_trust_style` | Agreeableness |
| 6 | Team struggling—speak up vs. quiet focus | `leadership_and_visibility_preference` | Extraversion |

<!-- EDIT 10 · §C Closing: removed orphan line "Lexical (LIWC) features were not computed…" (now lives only in §E); "discourage" instead of "reduce". -->
The verbatim participant-facing wording for all six prompts is given in **Appendix A**. Light example phrases in some prompts (e.g., wanting an explanation before trying a new method) were included to discourage very short answers, not to force multiple-choice responses.

## D. BFI-2-S Questionnaire and Scoring

<!-- EDIT 11 · §D Intro: italic scale anchors; joined first two sentences with "and". -->
The BFI-2-S comprises 30 statements rated from 1 (*disagree strongly*) to 5 (*agree strongly*) [5]. The web application collected one response per item, and domain scores were computed in the frontend before export. Construct definitions and validation evidence are reviewed in Background (Section II.B); here only the operational scoring used in this study is described.

<!-- EDIT 12 · §D Reverse-keyed items: "Of the 30 items, fifteen are…"; small wording polish. -->
**Reverse-keyed items.** Of the 30 items, fifteen are reverse-keyed in the manual. Before domain aggregation, those responses were transformed as \(s' = 6 - s\) on the 1–5 scale (equivalent to recoding 1↔5, 2↔4 and keeping 3 fixed). The reverse-keyed item numbers are: 1, 3, 7, 8, 10, 14, 17, 19, 20, 21, 24, 26, 27, 28, 30.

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

<!-- EDIT 13 · §D Closing: "Importantly,…" + "**only**… never passed to the live chatbot or… judge". -->
Exported session data store these five continuous domain means as `bfi_scores` (JSON). Importantly, they were used **only** in the offline correlation analysis (Section G) and were never passed to the live chatbot or to the transcript-only judge.

## E. Transcript Metrics

<!-- EDIT 14 · §E Transcript metrics: "as a simple proxy for response volume"; explicit Section G link. -->
For each session, user-authored words in the chat transcript were counted (assistant and system text excluded) as a simple proxy for response volume. This metric is used descriptively in Results and also defines the exploratory subgroup of participants with more than 100 user words (Section G). No LIWC or other dictionary-based lexical features were computed for the main reported analyses.

## F. Offline LLM Judge (Transcript-Only)

<!-- EDIT 15 · §F Intro: "**only**"; "strictly restricted"; "both by code path and by system-prompt rules". -->
Big Five estimates for validation were produced **only** in offline analysis (`analysis/judge_big_five.py`). Inputs were strictly restricted to the chat transcript: athlete `user` messages were formatted with scenario labels, while assistant prompts and any `bfi_scores` or `user_traits` fields were excluded both by code path and by system-prompt rules.

<!-- EDIT 16 · §F Model settings: "the five domains"; em-dash with "—importantly—an instruction to return *low confidence*". -->
**Model and call settings.** Each judgment used the OpenAI Chat Completions API with model `gpt-4o`, `temperature = 0.3`, and `response_format` set to JSON. The system prompt defines the five domains, a 1–5 rubric (1 = very low trait evidence in text, 5 = very high), trait-specific guidance, and—importantly—an instruction to return *low confidence* and a score of 3 when evidence is weak.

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

<!-- EDIT 17 · §F Closing: "as one line per session, with BFI scores attached only afterwards… never shown to the judge"; "—not a clinical diagnosis". -->
Records are appended to `analysis/output/judgments.jsonl` as one line per session, with BFI scores attached only afterwards for correlation and never shown to the judge. The whole step is therefore exploratory machine judgment for comparison with self-report—not a clinical diagnosis.

## G. Statistical Analysis

All inferential statistics were computed in Python (`scipy.stats`) on the N = 15 complete-case judgments. For each Big Five domain \(d\), let \(x_i = \text{BFI}_{d,i}\) and \(y_i = \text{LLM}_{d,i}\) for participant \(i\).

**Matched-domain correlations (primary).** Main outcomes were Spearman’s rank correlation \(\rho_d\) and Pearson’s product-moment correlation \(r_d\) between \(x\) and \(y\) on the same domain. Spearman assesses monotonic rank agreement; Pearson assesses linear agreement. Two-tailed p-values are reported descriptively; no multiple-comparison correction was applied (exploratory pilot).

**Bootstrap confidence intervals.** For each domain, 95% percentile bootstrap CIs for \(\rho_d\) and \(r_d\) were estimated with 5,000 resamples (sampling participants with replacement, fixed seed for reproducibility). Resamples with fewer than three unique pairs were skipped; if fewer than 100 successful bootstrap statistics were obtained, CIs were left undefined (`export_thesis_supplements.py`).

<!-- EDIT 18 · §G Cross-trait matrix: FIXED figure cross-ref (Figure 4 → Figure 6); added "As a secondary check,…". -->
**Cross-trait matrix (secondary).** As a secondary check, Kendall’s \(\tau\) was computed for every BFI × LLM domain pair (25 cells in total, N = 15) to visualise off-diagonal patterns (Figure 6 in Results). This matrix is supplementary to the matched-domain analysis presented in Results (Section C).

**Post-hoc subgroup.** After inspecting user word counts (Section E), matched-domain Spearman correlations were repeated for participants with more than 100 user words (n = 7). The rule was not pre-registered.

<!-- EDIT 19 · §G Pipeline: "In practice,…" opener; joined two short sentences with "then"; "All numerical outputs… come from…". -->
**Pipeline.** In practice, `run_llm_inference.py` loads `sessions.csv`, runs the judge when needed, calls `correlate_bfi.py` for matched-domain tables, and generates scatter plots. `correlate_subgroup.py` then applies the word-count filter, and `export_thesis_supplements.py` adds descriptives, bootstrap CIs, bar charts, and Kendall heatmaps. All numerical outputs cited in Results come from `analysis/output/`.
