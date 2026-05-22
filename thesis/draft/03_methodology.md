# Chapter 3 — Research Methodology

<!-- Target: ~900 words -->

## 3.1 Design of Research Questions

The research questions follow from the applied problem (communication support in football) and from prior work on language, questionnaires, and chatbot-based personality assessment [1]–[10]. RQ1 addresses feasibility: can a short structured interview produce analysable user language on mobile? RQ2 addresses descriptive alignment: do offline LLM domain scores correspond to BFI-2-S domain means when matched by trait? The study is an exploratory within-participants pilot, not a confirmatory validation trial. No directional hypotheses were pre-registered; p-values and correlations are reported descriptively.

## 3.2 Background Framework

The end-to-end pipeline is: informed consent and demographics → BFI-2-S → six-scenario chatbot interview → session export → transcript-only LLM Big Five judge (three runs averaged) → matched-domain correlation with BFI-2-S. BFI-2-S data are never passed into live chatbot prompts. During chat, the system extracts six coaching communication fields (preparation, pressure, methods, reflection, conflict, leadership); Big Five scoring occurs only offline. Each scenario maps mainly to one BFI domain (e.g., pressure to negative emotionality, conflict to agreeableness) for design clarity, not for live trait labelling. Figure 1 in the article summarises the participant flow; Appendix B shows the backend process-block chain.

## 3.3 Methodology

### Participants and procedure

Adults (18+) in team sport completed the study in English via a Lovable/React web app. Recruitment used coach-mediated links (Umeå FC, AIK FC, AEK FC) and peer outreach (Sweden and Greece). Among 138 opened sessions in analytics, **N = 15** met completeness criteria (BFI-2-S, full transcript, exported traits): twelve amateur, three semi-professional athletes. Ethics followed KTH low-risk guidelines and GDPR Art. 6(1)(a) consent; raw chat was not shared with coaches (see appended paper Section III.A).

### Instruments

**BFI-2-S:** Thirty items, 1–5 scale; reverse-keyed items recoded; domain means averaged over six items per domain [5]. **Chatbot:** Six hypothetical football prompts (Appendix A); live GPT-4o extracts structured communication summaries, not Big Five scores.

### Technical system

Frontend: Field Echo (`athlete-chat-profile.lovable.app`). Backend: Azure FastAPI, `AthleteChatbotV1`, LangChain, GPT-4o. Offline analysis: separate Python environment (`analysis/`), `judge_big_five.py`, `correlate_bfi.py`, `export_thesis_supplements.py`; outputs in `analysis/output/`.

### Offline LLM judgment

GPT-4o reads athlete transcript text only (temperature 0.3, JSON output). Three runs per participant; domain scores 1–5 averaged and rounded; confidence and evidence recorded. BFI scores attached only after judging for correlation, not shown to the model.

### Statistical analysis

Primary: Spearman ρ and Pearson r per matched domain (N = 15). Secondary: Kendall τ cross-trait matrix; bootstrap 95% CIs (5,000 resamples). Post-hoc subgroup: user words > 100 (n = 7). LIWC, embedding regression, and Gemini-based judging were not used.

### Ethical considerations

Non-diagnostic framing; voluntary consent; EU storage; limited retention; no use for hiring or labelling. Continued club use would require ongoing transparency about automation and confidentiality.

Full procedural and mathematical detail is in appended paper Section III.
