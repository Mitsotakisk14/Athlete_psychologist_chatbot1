Development of the Chatbot Interview Design

The design of the chatbot interview developed through several iterations. The initial idea was to create a coach-facing communication profile for football players, where the chatbot would ask broad questions about feedback, motivation, pressure, trust, and coach–athlete communication. This matched the applied goal of the thesis: to explore whether a lightweight chatbot could support coaching communication without replacing psychologists or formal assessment. The project proposal already frames the system as a short structured chatbot interaction combined with a validated Big Five questionnaire, with the aim of evaluating feasibility and statistical alignment rather than producing clinical diagnosis.

However, the first version of the questions was too broad and partly repetitive. Several questions asked about similar themes, such as feedback, criticism, trust, and communication barriers. From a product perspective, this was useful because it could generate a practical coach-facing summary. From a thesis perspective, however, it created a problem: the questions were not clearly linked to the five Big Five domains, which would make the later statistical comparison with BFI-2-S scores less clean. Since the study is based on a small expected sample, the interview needed to be more precise and efficient.

The design therefore moved through three main transitions.

Transition 1: From Product Profile to Research Instrument

The first transition was from a broad product-oriented profile to a research-focused interview. The earlier profile included fields such as preferred feedback style, motivation triggers, demotivation triggers, communication barriers, and a final coach recommendation. These were valuable for a future coaching product, but not all of them were equally useful for correlating with Big Five questionnaire scores.

The revised design keeps the applied football context but makes each question serve the research aim more directly. Instead of asking many general coach-communication questions, the chatbot now asks scenario-based questions designed to elicit language connected to specific Big Five domains. This keeps the chatbot useful for football players while making the data more suitable for analysis.

This also follows the core methodological boundary of the thesis: the LLM is not treated as the primary personality test. It is used as a standardized interview interface and structured summarizer. The actual validation is performed later by comparing chat-derived features with BFI-2-S scores. This distinction is important because the thesis aims to evaluate feasibility and alignment, not to claim that the chatbot replaces validated psychological instruments.

Transition 2: From Direct Trait Questions to Hypothetical Football Scenarios

The second transition was from direct or abstract questions to hypothetical football scenarios. A direct personality-style question, such as “Are you organized?” or “Are you outgoing?”, would overlap too much with the BFI-2-S and risk “teaching to the test.” It would also make the chatbot feel like a disguised personality questionnaire rather than a natural football interview.

Instead, each question was rewritten as a realistic football situation. For example, rather than asking about emotional stability directly, the chatbot asks the player to imagine making a costly mistake and receiving a strong reaction from the coach in front of teammates. This type of scenario gives the athlete room to describe their actual reaction, including frustration, embarrassment, calmness, motivation, or need for recovery. Similarly, instead of asking about openness directly, the chatbot asks how the athlete would respond to a new tactical idea, role, or training method.

This design makes the interview more natural for football players and more useful for language analysis. It also reduces questionnaire overlap because the BFI-2-S remains the ground-truth self-report instrument, while the chatbot collects behavioral and communication-oriented responses. The BFI-2-S provides five domain scores: Extraversion, Agreeableness, Conscientiousness, Negative Emotionality, and Open-Mindedness.

The final six questions were therefore designed around:

preparation and responsibility,
emotional response to pressure,
openness to new coaching methods,
tactical reflection and learning,
conflict and trust,
leadership and visibility.

Each question mainly targets one Big Five dimension, with at most one secondary dimension. This helps the later analysis because the relationship between each scenario and the expected trait domain is clearer.

Transition 3: From Long Interview to Time-Limited Athlete-Friendly Design

The third transition was driven by feasibility. Since participants also complete the BFI-2-S, the chatbot cannot be too long. A long interview led to fatigue, shorter answers, or dropout. This is especially important in a football setting, where athletes may complete the study on a phone before or after training. The frontend was therefore designed as a linear participant flow: consent and demographics, BFI-2-S, chatbot, and results/export.

The final design uses six richer questions instead of many short questions. This reduces repetition and keeps the total interaction manageable. Rather than using many follow-up questions, the main prompts include light examples to help participants understand the situation. For example, the openness question gives possible response anchors such as wanting an explanation, time to try the method, freedom to adapt it, or proof that it works. These examples are not intended to force a choice, but to make the question easier to answer.

This is important because the study depends on collecting usable language. If questions are too abstract, athletes may give very short answers. If there are too many questions, they may lose attention. The final format is a compromise: few questions, but each one is scenario-based and rich enough to produce analyzable text.

Connection to the Research Literature

The question design also reflects the language-personality literature. Pennebaker and King argued that linguistic style can be treated as a meaningful individual-difference signal, even when effects are modest. Later LIWC-based work formalized this idea through transparent word-count categories, such as pronouns, emotion words, cognitive-process words, social words, certainty, and negation. Tausczik and Pennebaker describe LIWC as a transparent method that counts words in psychologically meaningful categories.

This supports the decision to collect natural language rather than only multiple-choice answers. The chatbot questions are designed to elicit enough text for lexical analysis, such as word count, pronoun use, hedging, certainty, negation, emotion words, social/team words, and cognitive/reflection words. Yarkoni’s large-scale personality-language work also supports the broader assumption that personality traits can show systematic relationships with word use, although these relationships are not perfect and should be interpreted cautiously.

The chatbot assessment literature further supports the overall pipeline. Fan et al. describe an AI chatbot approach where participants complete open-ended chat responses, textual features are extracted from the conversation, and questionnaire-derived personality scores are used as the ground truth for modeling and validation. Their study used a much larger sample and machine learning models, while this thesis uses a smaller sample and therefore avoids strong ML claims. Instead, the thesis relies on transparent linguistic features, optional offline LLM-as-judge ratings, and correlation with BFI-2-S scores.
Final Chatbot Questions Used in the Study

The final chatbot interview consisted of six scenario-based questions. Each question was designed to be understandable for football players, short enough for a time-limited study, and connected to one main Big Five domain without directly copying BFI-2-S items.

1. Preparation and responsibility

Question:
“Let’s start! Think about the week before an important match. How do you usually prepare yourself, and what do you expect from the coach to help you be ready? For example, some players rely on routines and clear roles, while others prepare more independently.”

Main target: Conscientiousness
Secondary target: Open-Mindedness

This question was included to elicit language about routines, planning, discipline, self-management, role clarity, and expectations from the coach.

2. Emotional response to pressure

Question:
“Imagine you make a costly mistake and the coach reacts strongly in front of your teammates. What happens inside you in that moment, and what helps you regain control? For example, you might feel embarrassed, angry, not care, or feel motivated to improve.”

Main target: Negative Emotionality
Secondary target: Agreeableness

This question was included to elicit language about pressure, criticism, embarrassment, frustration, calmness, defensiveness, motivation, and recovery strategies.

3. Openness to new coaching methods

Question:
“Imagine a coach asks you to try a new role, training method, or tactical idea that feels unfamiliar at first. How would you react, and what would help you give it a real chance? For example, would you want an explanation, time to try it, freedom to adapt it, or proof that it works?”

Main target: Open-Mindedness
Secondary target: Conscientiousness

This question was included to elicit language about flexibility, curiosity, resistance, need for explanation, experimentation, and acceptance of change.

4. Tactical reflection and learning style

Question:
“After a match or training session, do you like to think deeply about what happened, ask questions, watch clips, or explore different ways to improve? Or do you prefer to move on and keep things simple? Explain what feels natural for you.”

Main target: Open-Mindedness
Secondary target: Conscientiousness

This question was included because Open-Mindedness can be difficult to capture in sport settings through only one scenario. It also provides useful language for lexical analysis, especially cognitive-process words, reflection language, and achievement-oriented words.

5. Conflict and trust style

Question:
“Imagine you disagree with a coach or teammate about something important, like your role, effort, or a decision. How would you usually handle that conversation? For example, would you speak up directly, wait for the right moment, try to understand their view, avoid conflict, or handle it another way?”

Main target: Agreeableness
Secondary target: Extraversion

This question was included to elicit language about disagreement, respect, listening, trust, directness, compromise, avoidance, blame, and cooperation.

6. Leadership and visibility preference

Question:
“Last question! Imagine the team is struggling in training or during a match. Do you usually speak up, encourage others, take responsibility, or focus quietly on your own role? Please answer in your own words, and include an example if one comes to mind.”

Main target: Extraversion
Secondary target: Conscientiousness

This question was included to elicit language about speaking up, encouraging others, taking responsibility, leadership, visibility, and quiet role-focused behavior.

Why These Questions Were Selected

The final six-question format was selected because it balances data quality and participant burden. Since participants also complete the BFI-2-S, adding too many chatbot questions could increase fatigue and reduce the quality of responses. Instead, the final version uses six richer hypothetical scenarios, each designed to invite personal reflection and natural language while remaining short enough for a practical pilot study.

The questions also avoid directly asking Big Five-style self-report items. For example, instead of asking whether the athlete is “organized” or “outgoing,” the chatbot asks about preparation before a match or behavior when the team is struggling. This keeps the chatbot interview separate from the BFI-2-S and reduces overlap between the elicitation method and the validation instrument.

In the final thesis design, the six questions serve three purposes:

They standardize the interview so every athlete responds to comparable football situations.
They produce natural language suitable for Pennebaker-style lexical analysis and optional LLM-as-judge scoring.
They remain applied to coaching, because each scenario reflects a real communication situation in football.
Final Logic of the Thesis Design

The final logic is therefore:

BFI-2-S provides the validated benchmark.
It gives the five Big Five domain scores for each participant.
The chatbot provides standardized football-specific language data.
It asks six scenario-based questions that map broadly onto the five Big Five domains.
The LLM structures the answers but does not replace the questionnaire.
It extracts six communication/research fields from the transcript, but it does not output Big Five scores during the live interaction.
The analysis compares chat-derived signals with BFI-2-S scores.
This can include Pennebaker-style lexical features, structured LLM summaries, and optional offline LLM-as-judge scores.
The study remains exploratory and feasibility-focused.
With a small sample, the aim is not to build a definitive predictive model, but to test whether short chatbot responses contain signals that show meaningful alignment with validated personality scores.

In this way, the final questionnaire is not just a shortened Big Five test. It is a football-specific language elicitation tool. The BFI-2-S remains the criterion measure, while the chatbot creates natural, scenario-based data that can be analyzed through transparent linguistic features and exploratory LLM judgment. This makes the design suitable for a master’s thesis because it combines applied sport relevance, responsible AI use, and a clear validation framework.

