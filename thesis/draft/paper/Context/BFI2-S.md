This is about BFI2S
The Big Five Inventory–2 Short Form (BFI-2-S) 
 
Here are a number of characteristics that may or may not apply to you. For example, do you agree that you are 
someone who likes to spend time with others? Please write a number next to each statement to indicate the extent 
to which you agree or disagree with that statement. 
 
1 
Disagree 
strongly 
2 
Disagree 
a little 
3 
Neutral; 
no opinion 
4 
Agree 
a little 
5 
Agree 
strongly 
 
I am someone who... 
 
1.   Tends to be quiet. 
2.   Is compassionate, has a soft heart. 
3.   Tends to be disorganized. 
4.   Worries a lot. 
5.   Is fascinated by art, music, or literature. 
6.   Is dominant, acts as a leader. 
7.   Is sometimes rude to others. 
8.   Has difficulty getting started on tasks. 
9.   Tends to feel depressed, blue. 
10.   Has little interest in abstract ideas. 
11.   Is full of energy. 
12.   Assumes the best about people. 
13.   Is reliable, can always be counted on. 
14.   Is emotionally stable, not easily upset. 
15.   Is original, comes up with new ideas. 
16.   Is outgoing, sociable. 
17.   Can be cold and uncaring. 
18.   Keeps things neat and tidy. 
19.   Is relaxed, handles stress well. 
20.   Has few artistic interests. 
21.   Prefers to have others take charge. 
22.   Is respectful, treats others with respect. 
23.   Is persistent, works until the task is finished. 
24.   Feels secure, comfortable with self. 
25.   Is complex, a deep thinker. 
26.   Is less active than other people. 
27.   Tends to find fault with others. 
28.   Can be somewhat careless. 
29.   Is temperamental, gets emotional easily. 
30.   Has little creativity. 
               
 
Please check: Did you write a number in front of each statement? 
BFI-2 items copyright 2015 by Oliver P. John and Christopher J. Soto. 
  
Scoring Key 
Item numbers for scoring the BFI-2-S domain and facet scales are listed below. Reverse-keyed items are denoted 
by “R.” Due to the limited reliability of the two-item facet scales, we only recommend using them in samples with 
approximately 400 or more observations. For more information about the BFI-2, visit the Colby Personality Lab 
website (http://www.colby.edu/psych/personality-lab/). 
Domain Scales 
Extraversion: 1R, 6, 11, 16, 21R, 26R 
Agreeableness: 2, 7R, 12, 17R, 22, 27R 
Conscientiousness: 3R, 8R, 13, 18, 23, 28R 
Negative Emotionality: 4, 9, 14R, 19R, 24R, 29 
Open-Mindedness: 5, 10R, 15, 20R, 25, 30R 
Facet Scales 
Sociability: 1R, 16 
Assertiveness: 6, 21R 
Energy Level: 11, 26R 
Compassion: 2, 17R 
Respectfulness: 7R, 22 
Trust: 12, 27R 
Organization: 3R, 18 
Productiveness: 8R, 23 
Responsibility: 13, 28R 
Anxiety: 4, 19R 
Depression: 9, 24R 
Emotional Volatility: 14R, 29 
Aesthetic Sensitivity: 5, 20R 
Intellectual Curiosity: 10R, 25 
Creative Imagination: 15, 30R 
Citations for the BFI-2 and BFI-2-S 
Soto, C. J., & John, O. P. (2017). The next Big Five Inventory (BFI-2): Developing and assessing a hierarchical 
model with 15 facets to enhance bandwidth, fidelity, and predictive power. Journal of Personality and Social 
Psychology, 113, 117-143. 
Soto, C. J., & John, O. P. (2017). Short and extra-short forms of the Big Five Inventory–2: The BFI-2-S and BFI
2-XS. Journal of Research in Personality, 68, 69-81. 


This the scoring part 
* Encoding: UTF-8.

* BFI-2-S Scoring and reliability

* Reverse negatively keyed BFI-2-S items.

RECODE
  bfi1, bfi3, bfi7, bfi8, bfi10, bfi14, 
  bfi17, bfi19, bfi20, bfi21, bfi24, bfi26, bfi27, bfi28, bfi30
  (1=5) (2=4) (3=3) (4=2) (5=1)
  INTO
  rbfi1, rbfi3, rbfi7, rbfi8, rbfi10, rbfi14, 
  rbfi17, rbfi19, rbfi20, rbfi21, rbfi24, rbfi26, rbfi27, rbfi28, rbfi30
.
EXECUTE.

* Score BFI-2-S facet scales.

COMPUTE bfi2s_e_sociability = MEAN(rbfi1,bfi16).
COMPUTE bfi2s_e_assertiveness = MEAN(bfi6,rbfi21).
COMPUTE bfi2s_e_energy_level = MEAN(bfi11,rbfi26).
COMPUTE bfi2s_a_compassion = MEAN(bfi2,rbfi17).
COMPUTE bfi2s_a_respectfulness = MEAN(rbfi7,bfi22).
COMPUTE bfi2s_a_trust = MEAN(bfi12,rbfi27).
COMPUTE bfi2s_c_organization = MEAN(rbfi3,bfi18).
COMPUTE bfi2s_c_productiveness = MEAN(rbfi8,bfi23).
COMPUTE bfi2s_c_responsibility = MEAN(bfi13,rbfi28).
COMPUTE bfi2s_n_anxiety = MEAN(bfi4,rbfi19).
COMPUTE bfi2s_n_depression = MEAN(bfi9,rbfi24).
COMPUTE bfi2s_n_emotional_volatility = MEAN(rbfi14,bfi29).
COMPUTE bfi2s_o_intellectual_curiosity = MEAN(rbfi10,bfi25).
COMPUTE bfi2s_o_aesthetic_sensitivity = MEAN(bfi5,rbfi20).
COMPUTE bfi2s_o_creative_imagination = MEAN(bfi15,rbfi30).
EXECUTE.

VARIABLE LABELS
   bfi2s_e_sociability "BFI-2-S E Sociability"
  /bfi2s_e_assertiveness "BFI-2-S E Assertiveness"
  /bfi2s_e_energy_level "BFI-2-S E Energy Level"
  /bfi2s_a_compassion "BFI-2-S A Compassion"
  /bfi2s_a_respectfulness "BFI-2-S A Respectfulness"
  /bfi2s_a_trust "BFI-2-S A Trust"
  /bfi2s_c_organization "BFI-2-S C Organization"
  /bfi2s_c_productiveness "BFI-2-S C Productiveness"
  /bfi2s_c_responsibility "BFI-2-S C Responsibility"
  /bfi2s_n_anxiety "BFI-2-S N Anxiety"
  /bfi2s_n_depression "BFI-2-S N Depression"
  /bfi2s_n_emotional_volatility "BFI-2-S N Emotional Volatility"
  /bfi2s_o_intellectual_curiosity "BFI-2-S O Intellectual Curiosity"
  /bfi2s_o_aesthetic_sensitivity "BFI-2-S O Aesthetic Sensitivity"
  /bfi2s_o_creative_imagination "BFI-2-S O Creative Imagination"
.

* Score BFI-2-S domain scales.

COMPUTE bfi2s_e = MEAN(bfi2s_e_sociability,bfi2s_e_assertiveness,bfi2s_e_energy_level).
COMPUTE bfi2s_a = MEAN(bfi2s_a_compassion,bfi2s_a_respectfulness,bfi2s_a_trust).
COMPUTE bfi2s_c = MEAN(bfi2s_c_organization,bfi2s_c_productiveness,bfi2s_c_responsibility).
COMPUTE bfi2s_n = MEAN(bfi2s_n_anxiety,bfi2s_n_depression,bfi2s_n_emotional_volatility).
COMPUTE bfi2s_o = MEAN(bfi2s_o_intellectual_curiosity,bfi2s_o_aesthetic_sensitivity,bfi2s_o_creative_imagination).
EXECUTE.

VARIABLE LABELS
   bfi2s_e "BFI-2-S Extraversion"
  /bfi2s_a "BFI-2-S Agreeableness"
  /bfi2s_c "BFI-2-S Conscientiousness"
  /bfi2s_n "BFI-2-S Negative Emotionality"
  /bfi2s_o "BFI-2-S Open-Mindedness"
.

* Reliability of BFI-2-S domain scales.

RELIABILITY VARIABLES = rbfi1,bfi16,bfi6,rbfi21,bfi11,rbfi26
  /SCALE (bfi2s_e) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi2,rbfi17,rbfi7,bfi22,bfi12,rbfi27
  /SCALE (bfi2s_a) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi3,bfi18,rbfi8,bfi23,bfi13,rbfi28
  /SCALE (bfi2s_c) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi4,rbfi19,bfi9,rbfi24,rbfi14,bfi29
  /SCALE (bfi2s_n) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi10,bfi25,bfi5,rbfi20,bfi15,rbfi30
  /SCALE (bfi2s_o) = ALL
  /SUMMARY = ALL.

* Reliability of BFI-2-S facet scales.

RELIABILITY VARIABLES = rbfi1,bfi16
  /SCALE (bfi2s_e_sociability) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi6,rbfi21
  /SCALE (bfi2s_e_assertiveness) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi11,rbfi26
  /SCALE (bfi2s_e_energy_level) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi2,rbfi17
  /SCALE (bfi2s_a_compassion) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi7,bfi22
  /SCALE (bfi2s_a_respectfulness) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi12,rbfi27
  /SCALE (bfi2s_a_trust) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi3,bfi18
  /SCALE (bfi2s_c_organization) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi8,bfi23
  /SCALE (bfi2s_c_productiveness) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi13,rbfi28
  /SCALE (bfi2s_c_responsibility) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi4,rbfi19
  /SCALE (bfi2s_n_anxiety) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi9,rbfi24
  /SCALE (bfi2s_n_depression) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi14,bfi29
  /SCALE (bfi2s_n_emotional_volatility) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi10,bfi25
  /SCALE (bfi2s_o_intellectual_curiosity) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi5,rbfi20
  /SCALE (bfi2s_o_aesthetic_sensitivity) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi15,rbfi30
  /SCALE (bfi2s_o_creative_imagination) = ALL
  /SUMMARY = ALL.



* BFI-2-XS Scoring and reliability

* Reverse negatively keyed BFI-2-XS items.

RECODE
  bfi1, bfi3, bfi7, bfi8, bfi10, bfi14
  (1=5) (2=4) (3=3) (4=2) (5=1)
  INTO
  rbfi1, rbfi3, rbfi7, rbfi8, rbfi10, rbfi14
.
EXECUTE.

* Score BFI-2-XS facet scales.

COMPUTE bfi2xs_e_sociability = MEAN(rbfi1).
COMPUTE bfi2xs_e_assertiveness = MEAN(bfi6).
COMPUTE bfi2xs_e_energy_level = MEAN(bfi11).
COMPUTE bfi2xs_a_compassion = MEAN(bfi2).
COMPUTE bfi2xs_a_respectfulness = MEAN(rbfi7).
COMPUTE bfi2xs_a_trust = MEAN(bfi12).
COMPUTE bfi2xs_c_organization = MEAN(rbfi3).
COMPUTE bfi2xs_c_productiveness = MEAN(rbfi8).
COMPUTE bfi2xs_c_responsibility = MEAN(bfi13).
COMPUTE bfi2xs_n_anxiety = MEAN(bfi4).
COMPUTE bfi2xs_n_depression = MEAN(bfi9).
COMPUTE bfi2xs_n_emotional_volatility = MEAN(rbfi14).
COMPUTE bfi2xs_o_intellectual_curiosity = MEAN(rbfi10).
COMPUTE bfi2xs_o_aesthetic_sensitivity = MEAN(bfi5).
COMPUTE bfi2xs_o_creative_imagination = MEAN(bfi15).
EXECUTE.

VARIABLE LABELS
   bfi2xs_e_sociability "BFI-2-XS E Sociability"
  /bfi2xs_e_assertiveness "BFI-2-XS E Assertiveness"
  /bfi2xs_e_energy_level "BFI-2-XS E Energy Level"
  /bfi2xs_a_compassion "BFI-2-XS A Compassion"
  /bfi2xs_a_respectfulness "BFI-2-XS A Respectfulness"
  /bfi2xs_a_trust "BFI-2-XS A Trust"
  /bfi2xs_c_organization "BFI-2-XS C Organization"
  /bfi2xs_c_productiveness "BFI-2-XS C Productiveness"
  /bfi2xs_c_responsibility "BFI-2-XS C Responsibility"
  /bfi2xs_n_anxiety "BFI-2-XS N Anxiety"
  /bfi2xs_n_depression "BFI-2-XS N Depression"
  /bfi2xs_n_emotional_volatility "BFI-2-XS N Emotional Volatility"
  /bfi2xs_o_intellectual_curiosity "BFI-2-XS O Intellectual Curiosity"
  /bfi2xs_o_aesthetic_sensitivity "BFI-2-XS O Aesthetic Sensitivity"
  /bfi2xs_o_creative_imagination "BFI-2-XS O Creative Imagination"
.

* Score BFI-2-XS domain scales.

COMPUTE bfi2xs_e = MEAN(bfi2xs_e_sociability,bfi2xs_e_assertiveness,bfi2xs_e_energy_level).
COMPUTE bfi2xs_a = MEAN(bfi2xs_a_compassion,bfi2xs_a_respectfulness,bfi2xs_a_trust).
COMPUTE bfi2xs_c = MEAN(bfi2xs_c_organization,bfi2xs_c_productiveness,bfi2xs_c_responsibility).
COMPUTE bfi2xs_n = MEAN(bfi2xs_n_anxiety,bfi2xs_n_depression,bfi2xs_n_emotional_volatility).
COMPUTE bfi2xs_o = MEAN(bfi2xs_o_intellectual_curiosity,bfi2xs_o_aesthetic_sensitivity,bfi2xs_o_creative_imagination).
EXECUTE.

VARIABLE LABELS
   bfi2xs_e "BFI-2-XS Extraversion"
  /bfi2xs_a "BFI-2-XS Agreeableness"
  /bfi2xs_c "BFI-2-XS Conscientiousness"
  /bfi2xs_n "BFI-2-XS Negative Emotionality"
  /bfi2xs_o "BFI-2-XS Open-Mindedness"
.

* Reliability of BFI-2-XS domain scales.

RELIABILITY VARIABLES = rbfi1,bfi6,bfi11
  /SCALE (bfi2xs_e) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi2,rbfi7,bfi12
  /SCALE (bfi2xs_a) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi3,rbfi8,bfi13
  /SCALE (bfi2xs_c) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = bfi4,bfi9,rbfi14
  /SCALE (bfi2xs_n) = ALL
  /SUMMARY = ALL.

RELIABILITY VARIABLES = rbfi10,bfi5,bfi15
  /SCALE (bfi2xs_o) = ALL
  /SUMMARY = ALL.
Apollo
