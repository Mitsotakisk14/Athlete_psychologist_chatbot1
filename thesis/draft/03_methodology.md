# Chapter 3 — Research Methodology

<!-- Target: ~900 words · narrative prose, matches the wrapper template -->

## 3.1 Design of Research Questions

Three football clubs (Umeå FC and AIK FC in Sweden, AEK FC in Greece) expressed interest in a lightweight tool that could give coaches structured insight into how individual players communicate, beyond standard match statistics and beyond long formal personality questionnaires. The focus therefore became finding an approach where two independent knowledge bases — a validated self-report personality instrument (BFI-2-S) and short football-specific chat answers — could be collected in one mobile session and then analysed in a way that reveals descriptive alignment or divergence between them. Previous work on chatbot-based personality assessment by Fan et al. had shown that machine-inferred Big Five scores can converge with self-report at large sample sizes (n = 1,444), while more recent LLM studies by Peters, Cerf, and Matz and by Zhu et al. reported that inference accuracy depends strongly on conversational setting and remains modest even on real interview transcripts. However, these studies relied on general populations and on much longer interactions than would be realistic for a mobile recruitment scenario in football. This highlighted the need for a small but transparent pilot that uses a short, sport-specific instrument and is honest about its statistical limits. The study was therefore designed as an exploratory within-participants pilot rather than a confirmatory validation trial, and no directional hypotheses were pre-registered.

Based on this foundation, the following research questions were designed:

1. Can a short, scenario-based chatbot interview collect usable communication-relevant language from football players in mobile recruitment conditions?
2. Do offline transcript-only LLM Big Five domain scores show descriptive alignment with BFI-2-S self-report at the matched-domain level?
3. Does response length (transcript volume) affect that alignment in an exploratory post-hoc subgroup?

## 3.2 Background Framework

The final sources were identified through a combination of Google Scholar search, DOI/publisher pages, arXiv records, and reference chaining from key papers. The background framework was divided into four categories: coach–athlete communication, Big Five and BFI-2-S measurement, personality inference from language, and chatbot/LLM-based personality assessment. The following keyword combinations were applied:

- "coach–athlete communication" AND "football"
- "coach–athlete relationship" AND "performance profiling"
- "Big Five" AND "BFI-2-S"
- "LIWC" AND "personality from language"
- "chatbot personality assessment" AND "Big Five"
- "LLM personality inference" AND "interview transcripts"
- "AI assessment ethics" AND "personality"

The initial search yielded approximately 10,500 articles. To narrow the scope, inclusion criteria were applied:

- recent publication for chatbot, LLM, and AI-assessment studies (after 2020);
- peer-reviewed;
- relevance to one of the four background categories.

Foundational older sources were included when they explained key concepts such as Big Five theory, BFI-2-S scoring, the coach–athlete relationship, and LIWC/personality-from-language. The background section eventually included 17 core academic sources, selected based on relevance, quality, and contribution to the study.

## 3.3 Methodology

This study adopted a mixed-methods approach to investigate the relationship between validated self-report personality scores and machine-inferred personality scores derived from football-specific chatbot transcripts. Each method was selected to align with the study's three research questions.

To capture validated self-report personality data, the Big Five Inventory–2 Short Form (BFI-2-S) was embedded in the web application as a 30-item questionnaire on a 1–5 agreement scale. The BFI-2-S was chosen for its brevity and Big Five domain coverage in a mobile recruitment context, and it provides the ground-truth criterion for matched-domain comparison, addressing the second research question.

To capture communication-relevant language, a six-scenario chatbot interview was implemented in `AthleteChatbotV1` (GPT-4o via LangChain) and deployed on an Azure FastAPI backend behind a Lovable/React frontend. The chatbot was used as a structured interviewer and as a field extractor during the live session, not as a Big Five scorer, addressing the first research question.

For the second research question, an offline transcript-only LLM judge (also GPT-4o, three independent runs per participant, temperature 0.3, JSON output) produced Big Five domain scores from athlete chat messages without access to BFI-2-S scores. Matched-domain alignment was then evaluated using Spearman ρ and Pearson r with 95% percentile bootstrap confidence intervals (5,000 resamples), and Kendall τ for the full 5 × 5 cross-trait matrix. Spearman was selected for its robustness to non-linear monotonic patterns and ordinal-like LLM scores, while Pearson supports comparison with prior validation work that reports linear correlations.

Despite these strengths, there were limitations. The sample (N = 15 complete cases) is small for confirmatory statistics, and supervised personality-from-language models such as elastic-net regression on LIWC features or fine-tuned transformer models were excluded because they require much larger labelled training data than this pilot can provide. Instead, the focus was placed on transparent descriptive statistics, bootstrap intervals, and a post-hoc word-count subgroup (n = 7, > 100 user words), which addresses the third research question descriptively but is explicitly not pre-registered.
