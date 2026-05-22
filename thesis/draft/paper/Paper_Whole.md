# Chat-Based Communication Profiling for Football Coaching Support
## Appended paper — full draft text (for literature / Background expansion)

---

# I. Introduction

Coach–athlete communication shapes how football players interpret feedback, handle pressure, and stay engaged in training and competition [1]. In academy and semi-professional environments, coaches often lack a lightweight, structured way to learn how individual athletes prefer to communicate—while sport psychology services remain limited in time and access. Digital tools that collect natural language in short, sport-specific interviews could support reflection and coaching conversations without replacing qualified practitioners or formal assessment.

Personality frameworks, especially the Big Five, offer a well-studied vocabulary for individual differences that may relate to communication style [4]. The Big Five Inventory–2 Short Form (BFI-2-S) provides a validated self-report benchmark in few items [5]. Questionnaires alone, however, do not capture how athletes describe behaviour in realistic football situations. Conversely, free text from interviews is rich but difficult to standardise without a clear protocol. Recent work on language and personality, and on AI-mediated conversation, suggests that structured chat combined with text-based inference may bridge this gap—though evidence in sport settings, on mobile devices, and with short transcripts remains limited [6], [8].

This thesis reports an exploratory feasibility pilot titled *Chat-Based Communication Profiling for Football Coaching Support*. The study evaluates a web-based workflow in which adult athletes first complete the BFI-2-S, then conduct a six-scenario chatbot interview about preparation, pressure, openness to new methods, reflection, conflict, and leadership visibility. During the live session, a large language model (LLM) acts as a structured interviewer and extracts six coaching-oriented communication fields; it does not assign Big Five scores to participants in real time. In a separate offline step, another LLM pass judges Big Five domains from the transcript only, without access to questionnaire answers, so that alignment with BFI-2-S can be tested descriptively.

The aim is not clinical diagnosis, talent selection, or replacement of psychologists. The aim is to test (1) whether the chat protocol collects usable communication-relevant language under realistic recruitment conditions, and (2) whether offline LLM judgments show rank-level correspondence with BFI-2-S domain scores in a small sample. A post-hoc check on participants who wrote more than 100 words is treated as exploratory only.

**Research questions**

1. Can a short structured chatbot interview collect usable communication-relevant language from football players?
2. Do offline LLM-inferred Big Five domain scores (from transcripts only) show descriptive alignment with BFI-2-S domain scores?

**Contributions.** The thesis contributes: (a) a football-specific, scenario-based chat instrument and deployed web stack (consent, BFI-2-S, chat, export); (b) a reproducible offline pipeline for transcript-only LLM judgment and correlation with BFI-2-S; and (c) pilot findings from N = 15 complete sessions (twelve amateur, three semi-professional athletes), including transparent reporting of weak main-sample correlations and attrition from a larger pool of initiated sessions.

**Scope.** The design is a single-context, small-N pilot. It does not include LIWC-style lexical modelling, embedding regression, or confirmatory hypothesis testing. Results are interpreted as feasibility and effect-size orientation for future work with larger samples and longer interviews.

The remainder of the paper is organised as follows. Section II reviews coach–athlete communication, the Big Five and BFI-2-S, personality from language, and chatbot-based assessment. Section III describes participants, ethics, the application, the interview, the offline judge, and statistical analysis. Section IV presents descriptive and correlational results. Section V discusses implications, limitations, and ethics. Section VI concludes. Appendices A–C provide verbatim chatbot prompts, the backend process-block diagram, and web UI screenshots.

---

# II. Background

## A. Coach–Athlete Communication in Football

Coach–athlete communication is central to how football players interpret feedback, handle pressure, and stay engaged in training and competition. In football, the coach does not only transmit technical or tactical information; the coach also shapes the emotional and relational environment in which players learn, make mistakes, accept criticism, and take responsibility. Dale and Wrisberg’s work on performance profiling in a team setting is particularly relevant to the present study because it shows how structured reflection can help athletes and coaches get on the “same page” [1]. Their approach supports the idea that athletes benefit from opportunities to express how they understand their own performance and needs, rather than only receiving external evaluation. This logic informed the chatbot design: the system asks football players to describe realistic situations such as preparing before an important match, reacting to public criticism, disagreeing with a coach or teammate, and deciding whether to speak up when the team is struggling.

The relational side of coaching is also important. Jowett and Poczwardowski describe the coach–athlete relationship as a social and interpersonal process, not only an instructional channel [2]. Trust, respect, closeness, commitment, and communication influence whether feedback is interpreted as useful, threatening, motivating, or unfair. Jowett and Ntoumanis operationalised this relationship through the Coach–Athlete Relationship Questionnaire, reinforcing that the coach–athlete dyad can be studied through measurable psychological constructs [3]. In the present methodology, this background justifies using scenario-based questions instead of abstract personality questions. The chatbot does not ask “Are you agreeable?” or “Are you emotionally stable?” It asks how the athlete handles disagreement, pressure, and leadership situations. In the Results and Discussion, this literature helps interpret the feasibility finding: even if transcript-based Big Five alignment is weak, the structured interview may still be useful as a communication-reflection tool for coaches and athletes.

## B. Big Five Personality and BFI-2-S

The Big Five framework provides the main personality benchmark for the study. John and Srivastava describe the Big Five as a broad taxonomy of individual differences, commonly organised into Extraversion, Agreeableness, Conscientiousness, Neuroticism or Negative Emotionality, and Openness or Open-Mindedness [4]. The value of this taxonomy for the present thesis is that it provides a recognised structure for comparing individual differences without inventing a new personality system. Each chatbot scenario was designed to connect mainly to one of these broad domains: leadership and visibility to Extraversion, conflict and trust to Agreeableness, preparation and responsibility to Conscientiousness, emotional response to pressure to Negative Emotionality, and openness to new coaching methods and tactical reflection to Open-Mindedness.

Soto and John’s BFI-2-S is used as the practical self-report benchmark because it measures the five Big Five domains in a short 30-item form [5]. This was important because the study was conducted through a mobile web application where participants completed both a questionnaire and a chatbot interview in one sitting. A longer inventory would increase participant burden and likely reduce completion. In the methodology, the BFI-2-S is therefore treated as the ground-truth questionnaire measure, while the chatbot is treated as a language-elicitation tool. Each BFI-2-S domain score is the mean of six relevant items after reverse scoring where required (operational detail in Methods, Section III.D). These five domain means are compared with offline LLM judge scores using Pearson and Spearman correlations. This separation is methodologically important: the live chatbot does not output Big Five scores, and the offline LLM judge does not receive BFI-2-S scores as input.

## C. Personality From Language

The present study is based on the assumption that short text responses can contain psychologically meaningful information. Mairesse et al. provide one of the most relevant computational foundations for this assumption. Their study used linguistic cues to automatically recognise personality in conversation and text, showing that personality-related patterns can be extracted from language rather than only from direct questionnaire responses [6]. This directly supports the methodological idea of collecting natural language from athletes and later asking whether transcript-based judgments align with self-report Big Five scores. However, the current thesis does not claim that short transcripts are enough for strong automatic personality prediction. Instead, language is treated as a potential signal that must be evaluated against BFI-2-S.

Tausczik and Pennebaker’s LIWC work explains why language can be studied systematically through features such as pronouns, affective words, cognitive-process words, social words, certainty, and negation [7]. Although the reported pipeline in this thesis does not compute LIWC-style features, this literature still justifies collecting transcript data and measuring response volume. It also helps explain one of the main limitations: some transcripts in the pilot were short, which may reduce the reliability of text-based inference. Larger language-personality studies, including work by Pennebaker and King, Yarkoni, Schwartz et al., and Park et al., show that personality can relate to word use at scale, but these studies typically rely on much larger text samples or larger participant pools [11]–[14]. Therefore, the present Results should be interpreted cautiously. Weak or non-significant correlations in the main sample do not necessarily disprove the language-personality idea; they may reflect the small N, short transcript length, and football-specific nature of the prompts.

## D. Chatbot-Based Personality Assessment

Fan et al. provide the closest methodological comparison to the present thesis. Their study examined how well an AI chatbot could infer personality by comparing machine-inferred scores with established self-report Big Five measures. Participants completed a Big Five self-report measure and then interacted with a chatbot; chatbot responses were used to derive machine-inferred personality scores, which were evaluated psychometrically [8]. The study used a much larger sample than the present thesis (n = 1,444) and examined reliability, factorial validity, convergent validity, discriminant validity, criterion-related validity, and incremental validity. Their results showed that machine-inferred personality scores can show meaningful convergent validity, but also that discriminant validity can be weaker, meaning that machine scores may not cleanly separate traits.

This comparison is important because it clarifies what the present thesis does and does not claim. Unlike Fan et al., this study does not train a machine-learning model, does not use a large sample, and does not attempt to validate a full automatic personality test. Instead, it uses a small football-specific pilot to test feasibility and descriptive alignment. The chatbot acts as a structured interviewer during the live session, while Big Five scoring is performed only offline by a transcript-only LLM judge. Recent LLM work supports the relevance of this exploratory approach: Peters, Cerf, and Matz found that LLMs can infer Big Five traits from free-form interactions, with performance depending strongly on conversational setting [9]; Peters and Matz also reported that GPT models can infer Big Five traits from social media text with modest average correlations [10]. These findings support using an LLM judge as an exploratory comparison method, while ethical work on AI assessment warns against overclaiming or using such tools for high-stakes decisions [15]. Thus, the present design deliberately frames LLM scoring as research-only and non-diagnostic.

---

# III. Materials and Methods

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

The BFI-2-S comprises 30 statements rated from 1 (disagree strongly) to 5 (agree strongly) [5]. The web application collected one response per item; domain scores were computed in the frontend before export. Construct definitions and validation evidence are reviewed in Background (Section II.B); here only the operational scoring used in this study is described.

**Reverse-keyed items.** Fifteen items are reverse-keyed in the manual. Before domain aggregation, those responses were transformed as s' = 6 - s on the 1–5 scale (equivalent to recoding 1↔5, 2↔4, keeping 3 fixed). Reverse-keyed item numbers: 1, 3, 7, 8, 10, 14, 17, 19, 20, 21, 24, 26, 27, 28, 30.

**Domain assignment and formula.** Each of the five domains is the arithmetic mean of six items after reversal: BFI_d = (1/6) × sum of s' over items in domain d. Table 5 lists item membership (R = reverse-keyed before averaging).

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

**Per-run output schema.** Each API call returned one JSON object with key `llm_big_five_judgment`. For every domain d: score (integer 1–5), confidence (low / medium / high), evidence (string quote or paraphrase from the athlete).

**Aggregation across runs.** For each participant, n_runs = 3 independent completions were executed. Let s_{d,r} be the integer score for domain d in run r. The stored score was: mean s_d = average of s_{d,r}, then LLM_d = round(clip(mean, 1, 5)). Confidence for the aggregated record was the minimum across runs (conservative). Evidence text was taken from the run whose s_{d,r} was closest to the mean. The raw mean was also logged as `score_mean_raw` for auditing.

Records were appended to `analysis/output/judgments.jsonl` (one line per session, BFI scores attached only for correlation, not shown to the judge). This step is exploratory machine judgment for comparison with self-report, not clinical diagnosis.

## G. Statistical Analysis

All inferential statistics were computed in Python (`scipy.stats`) on the N = 15 complete-case judgments. For each Big Five domain d, let x_i = BFI_{d,i} and y_i = LLM_{d,i} for participant i.

**Matched-domain correlations (primary).** Main outcomes were Spearman’s rank correlation ρ_d and Pearson’s product-moment correlation r_d between x and y on the same domain. Spearman assesses monotonic rank agreement; Pearson assesses linear agreement. Two-tailed p-values are reported descriptively; no multiple-comparison correction was applied (exploratory pilot).

**Bootstrap confidence intervals.** For each domain, 95% percentile bootstrap CIs for ρ_d and r_d were estimated with 5,000 resamples (sampling participants with replacement, fixed seed for reproducibility). Resamples with fewer than three unique pairs were skipped; if fewer than 100 successful bootstrap statistics were obtained, CIs were left undefined (`export_thesis_supplements.py`).

**Cross-trait matrix (secondary).** Kendall’s τ was computed for every BFI domain × LLM domain pair (25 cells, N = 15) to visualise off-diagonal patterns (Figure 4). This is supplementary to the matched-domain analysis in Results (Section C).

**Post-hoc subgroup.** After inspecting user word counts (Section E), matched-domain Spearman correlations were repeated for participants with more than 100 user words (n = 7). The rule was not pre-registered.

**Pipeline.** `run_llm_inference.py` loads `sessions.csv`, runs the judge when needed, calls `correlate_bfi.py` for matched-domain tables, and generates scatter plots. `correlate_subgroup.py` applies the word-count filter. `export_thesis_supplements.py` adds descriptives, bootstrap CIs, bar charts, and Kendall heatmaps. Numerical outputs cited in Results are from `analysis/output/`.

---

# IV. Results

## A. Participant and Completion Summary

Fifteen athletes completed the full study procedure: informed consent, the BFI-2-S questionnaire, and the structured chatbot interview (twelve amateur, three semi-professional). All exported sessions included BFI domain scores, a full chat transcript, and backend communication-trait summaries, so the analysis cohort had no attrition after enrolment (15/15). This sample size was planned as an exploratory feasibility pilot rather than a powered validation study.

Transcript length was assessed by counting user-authored words in the chat (assistant prompts excluded). Across participants, user word count ranged from 40 to 200 words (M = 107.1, SD = 55.5). These volumes were sufficient to run the offline transcript-only LLM judge pipeline on every session, which addresses the feasibility of collecting communication-relevant language in a short mobile-friendly interview. Session duration derived from export timestamps was not analysed because completion-time fields in the export were unreliable.

Recruitment channels, inclusion criteria, and ethics framing are described in Methods (Section A). The present analysis uses the complete-case export (N = 15), not the full set of initiated platform sessions.

## B. Descriptive Statistics

Table 1 summarises BFI-2-S domain means and standard deviations (self-report ground truth) alongside means and standard deviations from the offline LLM judge applied to the same transcripts. BFI scores are continuous domain means on a 1–5 scale; LLM judge scores are integer ratings (1–5) averaged over three independent judge runs per participant.

**Table 1.** Descriptive statistics for BFI-2-S and transcript-only LLM judge domain scores (N = 15).

| Domain | BFI M (SD) | LLM judge M (SD) |
|--------|------------|------------------|
| Extraversion | 3.39 (0.50) | 3.33 (0.82) |
| Agreeableness | 3.90 (0.28) | 3.53 (0.52) |
| Conscientiousness | 3.74 (0.47) | 3.13 (0.64) |
| Negative emotionality | 2.48 (0.55) | 2.87 (0.92) |
| Open-mindedness | 3.64 (0.48) | 4.13 (0.52) |

At the group level, mean differences between instruments were small for extraversion (LLM − BFI = −0.06) but larger for agreeableness (−0.37), conscientiousness (−0.61), negative emotionality (+0.39), and open-mindedness (+0.49). The LLM judge tended to rate open-mindedness higher and conscientiousness lower than participants’ self-reports on the BFI-2-S. These patterns indicate systematic scale-level differences between a questionnaire and a transcript-based judge; they do not, by themselves, establish whether participant rankings align across instruments. Rank alignment was evaluated with correlation analyses in Section C.

## C. LLM Judgment and BFI-2-S Correlations

Matched-domain associations were computed between each participant’s BFI-2-S domain mean and the corresponding LLM judge domain score (e.g., BFI extraversion vs. LLM extraversion). Table 2 reports Spearman ρ and Pearson r for the main sample (N = 15). Figure 2 shows BFI-2-S scores on the horizontal axis and LLM judge scores on the vertical axis for each domain. Figure 3 displays the Spearman coefficients in bar form.

**Table 2.** Matched-domain correlations between BFI-2-S and transcript-only LLM judge scores (N = 15).

| Domain | Spearman ρ | p | Pearson r | p |
|--------|------------|---|-----------|---|
| Open-mindedness | .24 | .38 | .26 | .36 |
| Extraversion | .21 | .44 | .13 | .65 |
| Agreeableness | .19 | .50 | .23 | .40 |
| Conscientiousness | .18 | .53 | −.04 | .90 |
| Negative emotionality | −.12 | .66 | −.10 | .72 |

No matched-domain correlation reached conventional significance at α = .05. Spearman coefficients were positive and small for open-mindedness, extraversion, agreeableness, and conscientiousness (ρ = .18 to .24), and near zero and negative for negative emotionality (ρ = −.12). Pearson results were consistent in direction but equally non-significant, including a near-zero association for conscientiousness (r = −.04, p = .90).

Given the pilot sample size, bootstrap 95% confidence intervals for Spearman ρ were wide and, where estimable, spanned zero (e.g., extraversion: −.30 to .65; agreeableness: −.39 to .68). These intervals reflect high uncertainty rather than evidence of null effects. Kendall τ cross-trait matrices and supplementary plots are reported in Section D.

In summary, under the main N = 15 analysis, offline LLM judgments from chat transcripts showed weak, non-significant rank correspondence with BFI-2-S domain scores. The study therefore does not support confirmatory alignment between the two instruments in this sample; the results are reported as exploratory effect sizes for a feasibility pilot. Stronger claims would require a larger sample, longer user responses, and pre-registered analysis plans.

## D. Exploratory Subgroup and Secondary Analyses

Because many transcripts were short (Section A), a post-hoc subgroup analysis was run on participants with more than 100 user words (n = 7; eight excluded). The cutoff was chosen after inspecting the word-count distribution, not pre-registered. Table 3 reports matched-domain Spearman correlations for this subgroup. Figure 5 shows the corresponding scatter plots.

**Table 3.** Matched-domain Spearman correlations for participants with user word count > 100 (n = 7).

| Domain | Spearman ρ | p |
|--------|------------|---|
| Open-mindedness | .76 | .05 |
| Extraversion | .43 | .33 |
| Agreeableness | .08 | .87 |
| Conscientiousness | .00 | 1.00 |
| Negative emotionality | −.26 | .57 |

Open-mindedness showed the largest coefficient (ρ = .76, p = .05); Pearson r for the same pair was .72 (p = .07). Other domains remained weak and non-significant, including a null Spearman estimate for conscientiousness (ρ = .00). With only seven participants, these estimates are unstable and should not replace the main N = 15 findings in Section C.

As a secondary check, Kendall τ was computed for all BFI domain × LLM judge domain pairings (cross-trait matrix, N = 15). Figure 4 summarises this matrix. Off-diagonal cells indicate whether language judged as one trait co-varied with self-report on another; the matched-domain diagonal corresponds to Table 2. Cross-trait patterns were not interpreted as confirmatory evidence given the small sample and multiple implicit comparisons.

---

# V. Discussion

## A. Interpretation of Findings

This study asked whether a short, football-oriented chatbot could elicit usable language from athletes and whether offline LLM judgments of Big Five domains from those transcripts align with BFI-2-S self-report. On the first point, the answer is cautiously positive: all 15 complete cases yielded transcripts sufficient for the judge pipeline, with user word counts between 40 and 200 (M = 107). Mobile-first delivery and a six-prompt structure proved workable in club and peer outreach settings, although many more users opened the app than finished (Methods, Section A).

On the second point, matched-domain rank alignment was weak and non-significant at N = 15 (Results, Section C). That does not disprove a future relationship, but it does mean this sample cannot support claims that transcript-only LLM scoring recovers BFI-2-S ordering. Group means also diverged systematically—especially conscientiousness (judge lower) and open-mindedness (judge higher)—so the instruments measure overlapping constructs with different biases, not interchangeable scales.

The post-hoc subgroup with more than 100 user words (n = 7) showed a larger open-mindedness correlation (ρ = .76, p = .05). That pattern is consistent with the idea that thin transcripts limit signal, but the subgroup was small, not pre-registered, and unstable for other domains. It should be treated as hypothesis-generating for longer interviews, not as evidence that alignment is already established.

Overall, the thesis demonstrates feasibility of the chat instrument and pipeline under real recruitment constraints; it does not demonstrate validated personality inference from chat text alone.

## B. Practical Implications for Football Coaching

The live system was designed for applied communication profiling, not clinical assessment. During the interview, the backend extracts six scenario-linked communication fields (preparation, pressure response, openness to methods, reflection style, conflict/trust, leadership visibility) that can be read by coaches as structured summaries of how an athlete describes handling common situations. Those outputs are closer to the product vision than the offline Big Five judge, which was included for research comparison only.

Coaches should not use LLM-derived Big Five scores—or BFI-2-S results collected in the same session—for selection, screening, or labeling athletes. Even with stronger future correlations, personality scores in sport settings risk misuse and over-interpretation. A more appropriate near-term use is reflective conversation support: giving athletes a structured way to articulate preferences and friction points, under clear confidentiality (Methods, Section A), while the research stream continues to test whether language features track validated traits at larger N and greater transcript depth.

## C. Limitations and Future Research

The dominant limitation is sample size and funnel attrition: many sessions started, but only 15 met completeness criteria for correlation. With five domains, estimates are imprecise and p-values have little confirmatory value. The sample is a convenience mix tied to the researcher’s networks (Sweden and Greece, largely mobile completion), twelve amateur and three semi-professional athletes, and English-only administration—conditions that may narrow expressiveness and generalisability.

BFI-2-S domain scores carry their own measurement error and social-desirability bias; correlating against them tests agreement with self-report, not objective truth. Transcripts were short for lexical methods such as LIWC; the thesis therefore relied on LLM judgment, which introduces model-version dependence and non-determinism despite repeated runs. BFI-2-S always preceded the chat, so order effects cannot be ruled out. There was no human rater baseline, test-retest, or held-out validation set.

Future work should pre-register hypotheses, target a larger and more diverse athlete sample (including women, other sports, and professional pathways where appropriate), lengthen or scaffold chat responses, and compare LLM judges with transparent lexical features and human coding. Coach feedback on the six communication summaries would clarify applied value independent of Big Five alignment. Optional replication with updated models should report version and temperature explicitly.

## D. Ethical Considerations

The study was positioned as low-risk observational research with explicit GDPR consent, data minimisation, EU storage, limited retention, and a clear statement that raw chat content would not be shared with coaches (Methods, Section A). Participants were not diagnosed or classified for mental health; the LLM was framed as a structured interview and research tool, not a psychologist replacement. Continued deployment in clubs would require ongoing transparency about automation, voluntary participation, and governance if insights ever move from individual reflection to team-level reporting.

---

# VI. Conclusion

This thesis examined whether a short, football-oriented chatbot interview can collect usable language from athletes and whether offline LLM judgments of Big Five domains from those transcripts align with BFI-2-S self-report in an exploratory pilot (N = 15 complete sessions).

The chat protocol and web stack proved feasible under real recruitment: every analysed case yielded enough user text for transcript-only judging, and the six-scenario design was deliverable on mobile after consent and the BFI-2-S. Substantial funnel attrition (many sessions started, few complete exports) shows that shortening and clarifying the participant journey remains important before any wider rollout.

Alignment between LLM judge scores and BFI-2-S domain means was weak and non-significant in the main sample. The study therefore does not support using this offline LLM step as a validated substitute for the questionnaire at small N and typical transcript length. A post-hoc subgroup with longer user text suggested somewhat stronger open-mindedness correspondence; that finding is hypothesis-generating only and requires a pre-registered, larger follow-up.

For coaching practice, the more immediate output is the six structured communication summaries produced during the live interview—not the research-only Big Five judge. Any future deployment should preserve confidentiality, avoid selection or labelling uses, and pair tooling with professional judgment.

Further work should increase sample size and response depth, add coach feedback on communication summaries, compare LLM judging with lexical and human-coded features, and report model versions and analysis plans transparently. With those steps, chat-based profiling may clarify whether language collected in sport-specific scenarios can complement—not replace—established personality measurement for coach–athlete communication support.

---

# Appendices

## Appendix A — Verbatim chatbot interview prompts

The following wording was shown to participants (English). Scenario order followed the backend field sequence in Methods, Table 4.

**A.1 Preparation and responsibility** (primary domain: conscientiousness)

Let's start! Think about the week before an important match. How do you usually prepare yourself, and what do you expect from the coach to help you be ready? For example, some players rely on routines and clear roles, while others prepare more independently.

**A.2 Emotional response to pressure** (primary domain: negative emotionality)

Imagine you make a costly mistake and the coach reacts strongly in front of your teammates. What happens inside you in that moment, and what helps you regain control? For example, you might feel embarrassed, angry, not care, or feel motivated to improve.

**A.3 Openness to new coaching methods** (primary domain: open-mindedness)

Imagine a coach asks you to try a new role, training method, or tactical idea that feels unfamiliar at first. How would you react, and what would help you give it a real chance? For example, would you want an explanation, time to try it, freedom to adapt it, or proof that it works?

**A.4 Tactical reflection and learning style** (primary domain: open-mindedness)

After a match or training session, do you like to think deeply about what happened, ask questions, watch clips, or explore different ways to improve? Or do you prefer to move on and keep things simple? Explain what feels natural for you.

**A.5 Conflict and trust style** (primary domain: agreeableness)

Imagine you disagree with a coach or teammate about something important, like your role, effort, or a decision. How would you usually handle that conversation? For example, would you speak up directly, wait for the right moment, try to understand their view, avoid conflict, or handle it another way?

**A.6 Leadership and visibility preference** (primary domain: extraversion)

Last question! Imagine the team is struggling in training or during a match. Do you usually speak up, encourage others, take responsibility, or focus quietly on your own role? Please answer in your own words, and include an example if one comes to mind.

## Appendix B — Backend process-block diagram

Figure B.1 shows the main AthleteChatbotV1 process-block chain (classify user message → moderate if needed → extract six user_traits → completion check → next scenario question). The first-message branch and moderation short-circuit are omitted for clarity. Source: app/chatbots/athlete/chatbot.py; image file: backend_process_blocks.png.

## Appendix C — Web application screenshots

Five screenshots document the participant-facing UI (mobile layout): (C.1) consent screen, (C.2) demographics/context fields, (C.3) BFI-2-S questionnaire, (C.4) chatbot interview, (C.5) completion or export step. They are placed in the appendix so the main text stays within word limits; Methods (Section B) refers to Figure 1 for a single overview of the flow.
