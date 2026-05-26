# IV. Results

<!-- Target: ~1,200 words total · complete (§A–D) from CONTEXT.md and analysis/output -->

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

<!-- ◆ NEW · Table 1b + comparison paragraph for long-transcript subgroup (descriptive companion to Table 3). -->
To check whether longer user responses reduce the mean-level gap between the two instruments, the same descriptive statistics were computed on the post-hoc subgroup with more than 100 user words (n = 7 of 15). These seven participants are the same long-transcript cases used for the Spearman estimates in Table 3, so Table 1b is the descriptive companion to Table 3. BFI scores remain continuous domain means on a 1–5 scale, and LLM judge scores remain integer 1–5 ratings averaged over three independent transcript-only runs per participant.

**Table 1b.** Descriptive statistics for BFI-2-S and transcript-only LLM judge domain scores in the post-hoc subgroup with user word count > 100 (n = 7).

| Domain | BFI M (SD) | LLM judge M (SD) | LLM − BFI |
|--------|------------|------------------|-----------|
| Extraversion | 3.43 (0.53) | 3.29 (0.76) | −0.14 |
| Agreeableness | 3.98 (0.24) | 3.57 (0.53) | −0.40 |
| Conscientiousness | 3.55 (0.54) | 3.14 (0.69) | −0.41 |
| Negative emotionality | 2.52 (0.66) | 3.14 (0.90) | +0.62 |
| Open-mindedness | 3.55 (0.49) | 4.14 (0.69) | +0.60 |

The directions of the mean differences are preserved when the analysis is restricted to the long-transcript subgroup: the LLM judge still scores conscientiousness and agreeableness slightly below BFI-2-S and negative emotionality and open-mindedness slightly above it. The size of the gap, however, changes. For conscientiousness the mean gap narrows clearly (LLM − BFI moves from −0.61 at N = 15 to −0.41 at n = 7), and for extraversion the absolute gap remains small in both samples (−0.06 vs −0.14, within typical LLM rating noise). For negative emotionality and open-mindedness the gap grows (+0.39 → +0.62 and +0.49 → +0.60), suggesting the LLM judge over-rates these traits even more when it has more text to read. Variability tells a similar story: the LLM SDs remain larger than the BFI SDs in every domain (ratios 1.27–2.19), so the judge is still spread wider than self-report rather than narrower. Overall, the longer-transcript subgroup is *partly* promising — the conscientiousness misalignment improves and the matched correlation for open-mindedness rises to ρ = .76 in Table 3 — but mean-level deviations do not collapse uniformly, and with only n = 7 these shifts are descriptive rather than evidence that the chatbot becomes substantially more accurate as user word count grows.

## C. LLM Judgment and BFI-2-S Correlations

Matched-domain associations were computed between each participant’s BFI-2-S domain mean and the corresponding LLM judge domain score (e.g., BFI extraversion vs. LLM extraversion). Table 2 reports Spearman ρ and Pearson r for the main sample (N = 15). **Figure 4** shows BFI-2-S scores on the horizontal axis and LLM judge scores on the vertical axis for each domain. **Figure 5** displays the Spearman coefficients in bar form.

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

Because many transcripts were short (Section A), a post-hoc subgroup analysis was run on participants with more than 100 user words (n = 7; eight excluded). The cutoff was chosen after inspecting the word-count distribution, not pre-registered. Table 3 reports matched-domain Spearman correlations for this subgroup. **Figure 7** shows the corresponding scatter plots.

**Table 3.** Matched-domain Spearman correlations for participants with user word count > 100 (n = 7).

| Domain | Spearman ρ | p |
|--------|------------|---|
| Open-mindedness | .76 | .05 |
| Extraversion | .43 | .33 |
| Agreeableness | .08 | .87 |
| Conscientiousness | .00 | 1.00 |
| Negative emotionality | −.26 | .57 |

Open-mindedness showed the largest coefficient (ρ = .76, p = .05); Pearson r for the same pair was .72 (p = .07). Other domains remained weak and non-significant, including a null Spearman estimate for conscientiousness (ρ = .00). With only seven participants, these estimates are unstable and should not replace the main N = 15 findings in Section C.

As a secondary check, Kendall τ was computed for all BFI domain × LLM judge domain pairings (cross-trait matrix, N = 15). **Figure 6** summarises this matrix. Off-diagonal cells indicate whether language judged as one trait co-varied with self-report on another; the matched-domain diagonal corresponds to Table 2. Cross-trait patterns were not interpreted as confirmatory evidence given the small sample and multiple implicit comparisons.
