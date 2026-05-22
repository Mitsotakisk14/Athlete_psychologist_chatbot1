# I. Introduction

<!-- Target: ~600 words · Word-ready -->

Coach–athlete communication shapes how football players interpret feedback, handle pressure, and stay engaged in training and competition [CITE: coach-athlete-communication-1]. In academy and semi-professional environments, coaches often lack a lightweight, structured way to learn how individual athletes prefer to communicate—while sport psychology services remain limited in time and access. Digital tools that collect natural language in short, sport-specific interviews could support reflection and coaching conversations without replacing qualified practitioners or formal assessment.

Personality frameworks, especially the Big Five, offer a well-studied vocabulary for individual differences that may relate to communication style [CITE: big-five-framework]. The Big Five Inventory–2 Short Form (BFI-2-S) provides a validated self-report benchmark in few items [CITE: bfi-2-s-manual-or-validation]. Questionnaires alone, however, do not capture how athletes describe behaviour in realistic football situations. Conversely, free text from interviews is rich but difficult to standardise without a clear protocol. Recent work on language and personality, and on AI-mediated conversation, suggests that structured chat combined with text-based inference may bridge this gap—though evidence in sport settings, on mobile devices, and with short transcripts remains limited [CITE: nlp-personality-short-text; CITE: chatbot-personality-study-1].

This thesis reports an exploratory feasibility pilot titled *Chat-Based Communication Profiling for Football Coaching Support*. The study evaluates a web-based workflow in which adult athletes first complete the BFI-2-S, then conduct a six-scenario chatbot interview about preparation, pressure, openness to new methods, reflection, conflict, and leadership visibility. During the live session, a large language model (LLM) acts as a structured interviewer and extracts six coaching-oriented communication fields; it does not assign Big Five scores to participants in real time. In a separate offline step, another LLM pass judges Big Five domains from the transcript only, without access to questionnaire answers, so that alignment with BFI-2-S can be tested descriptively.

The aim is not clinical diagnosis, talent selection, or replacement of psychologists. The aim is to test (1) whether the chat protocol collects usable communication-relevant language under realistic recruitment conditions, and (2) whether offline LLM judgments show rank-level correspondence with BFI-2-S domain scores in a small sample. A post-hoc check on participants who wrote more than 100 words is treated as exploratory only.

**Research questions**

1. Can a short structured chatbot interview collect usable communication-relevant language from football players?
2. Do offline LLM-inferred Big Five domain scores (from transcripts only) show descriptive alignment with BFI-2-S domain scores?

**Contributions.** The thesis contributes: (a) a football-specific, scenario-based chat instrument and deployed web stack (consent, BFI-2-S, chat, export); (b) a reproducible offline pipeline for transcript-only LLM judgment and correlation with BFI-2-S; and (c) pilot findings from N = 15 complete sessions (twelve amateur, three semi-professional athletes), including transparent reporting of weak main-sample correlations and attrition from a larger pool of initiated sessions.

**Scope.** The design is a single-context, small-N pilot. It does not include LIWC-style lexical modelling, embedding regression, or confirmatory hypothesis testing. Results are interpreted as feasibility and effect-size orientation for future work with larger samples and longer interviews.

The remainder of the paper is organised as follows. Section II reviews coach–athlete communication, the Big Five and BFI-2-S, personality from language, and chatbot-based assessment. Section III describes participants, ethics, the application, the interview, the offline judge, and statistical analysis. Section IV presents descriptive and correlational results. Section V discusses implications, limitations, and ethics. Section VI concludes. Appendices A–C provide verbatim chatbot prompts, the backend process-block diagram, and web UI screenshots.
