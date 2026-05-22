# V. Discussion

<!-- Target: ~800 words total · exploratory pilot tone; cross-ref Results without repeating tables -->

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
