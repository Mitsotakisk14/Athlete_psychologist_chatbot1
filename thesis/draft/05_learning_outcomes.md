# Chapter 5 — Fulfillment of Learning Outcomes

<!-- Target: ~700 words (~100 per subsection) -->

## 5.1 Scientific Knowledge and Methodology

The project integrates sport psychology (coach–athlete communication, BFI-2-S), natural language processing, and LLM-based assessment literature [1]–[15]. Methods combine a within-participants exploratory design, descriptive and correlational statistics (Spearman, Pearson, Kendall, bootstrap intervals), and a reproducible Python analysis pipeline. The thesis distinguishes live coaching-oriented field extraction from offline research-only Big Five judging—a boundary grounded in validation and ethics literature [8], [15]. Details appear in Chapters 2–3 and appended paper Sections II–III.

## 5.2 Systematic Information Gathering

Background knowledge was gathered through database and scholarly search (coach–athlete, Big Five, LIWC, chatbot personality, LLM inference), supervisor input, and iterative piloting of chat questions (`Context/Chatbot_Questionnaire.md`). The BFI-2-S was selected for brevity and domain coverage. Technical documentation covered FastAPI, LangChain, OpenAI APIs, and Lovable/Supabase export. Participant data were collected under documented consent and completeness rules for analysis.

## 5.3 Handling Complex Questions

The thesis spans software engineering, psychometrics, and applied sport context. Key integrative choices included: scenario-based prompts instead of duplicate questionnaire items; transcript-only judging to avoid circularity; small-N transparent reporting instead of over-claiming ML validity; and treating short text as a limiting factor rather than ignoring it. Trade-offs between product-style coaching summaries and research-style BFI comparison were resolved by separating pipelines.

## 5.4 Planning and Execution

Work proceeded from instrument design → Lovable frontend → Azure backend chatbot → session export → offline judge and correlation scripts → thesis and article writing. The study was executed with club and peer recruitment; analysis outputs (tables, figures in `analysis/output/`) support the reported N = 15 results. Version-controlled code in the repository documents implementation.

## 5.5 Clear Communication and Argumentation

Findings are communicated in a thesis wrapper (Chapters 1–5) and a full appended article (Sections I–VI). The summary chapter (4) distils results for readers who start with the thesis body. Non-technical readers are told explicitly that the tool supports reflection and research comparison, not diagnosis or selection. Visual materials (figures, appendices, optional UI screenshots) support reproducibility.

## 5.6 Scientific, Social, and Ethical Assessments

The study was low-risk observational research with GDPR consent, data minimisation, EU storage, and a clear rule that raw chat would not be shared with coaches. Socially, the aim is to support athlete voice and coach understanding, not to replace psychologists. Risks of bias (convenience sample, English-only, LLM version drift) are stated in the discussion. AI personnel-selection ethics [15] informed the non-diagnostic framing.

## 5.7 Research and Development Readiness

A working prototype (web app, API, analysis scripts) demonstrates readiness for iterative R&D: longer pilots, coach feedback on the six summaries, and optional lexical features. The architecture (frontend, FastAPI process blocks, offline judge) is documented for extension. Next steps require larger pre-registered studies before any club deployment beyond supervised research.
