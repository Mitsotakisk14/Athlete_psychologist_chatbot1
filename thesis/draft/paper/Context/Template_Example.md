This is an example of another person's thesis that we are using his template . Everything will be replaced from abstract and after. While you are completely especially for the summary you can see how he is doing it but we will adapt completely to our thesis. It would be convinient if we manage to replace close to the same size of text in each section.
 



Degree Project in Sports Technology Second Cycle, 30 credits

Chat-Based Communication Profiling for Football Coaching Support
Dimitrios Katsoridas
 





















This page intentionally left blank.
 
 


Chat-Based Communication Profiling for Football Support
Dimitrios Katsoridas







Master’s Program, Sports Technology Supervisor: Maksims Kornevs
Reviewer: Jonas Willén Examiner: Sebastiaan Meijer
School of Engineering Sciences in Chemistry, Biotechnology and Health
Swedish title: 
TRITA – CBH-GRU-2026
 




















This page intentionally left blank.
 
Abstract
A coach and athlete interaction can affect motivation, learning, and performance development in sports. The personality of an athlete differs and plays an important role in how athletes interpret feedback and interact with coaches. The study explores whether a short structured chatbot conversation can provide language data that allows estimation of Big Five related communication tendencies in football players. The chatbot is instructed to collect conversational responses from the transcript and analyze them using regression modelling. The resulting estimates are compared with questionnaire-based personality scores to evaluate their statistical alignment. The questionnaire will be based on the Big Five Framework, which is considered the top benchmark regarding personality assessment. The thesis goal is to assess whether a practical and scalable support tool for athletes and coaches can be developed to understand communication tendencies and be used in football coaching contexts. The work focuses on feasibility and responsible use rather than replacing professional or psychologist judgement. 

Keywords
Talent Identification, Bayesian Networks, Causal Loop Diagrams, Sensitivity Analysis.
 




















This page intentionally left blank.
 
Sammanfattning
Effektiv talangidentifiering kan gynna fotbollsklubbar både genom att spelare tar klivet upp till A-laget och genom potentiella transferintäkter. Tidigare studier har främst fokuserat på fysiska, psykologiska och tekniska förmågor, men fotbollens dynamiska karaktär innebär utmaningar i talangidentifiering på grund av spelets oförutsägbarhet. Dessutom bygger många variabler på subjektiva bedömningar, vilket kan introducera bias eller ge upphov till inkonsekventa omdömen. I samarbete med AIK Fotboll, en av Sveriges främsta elitklubbar, undersöktes möjligheten att kombinera subjektiva utvärderingar med objektiva prestationsdata, specifikt för ungdomslag från U14 till U19. Genom en serie workshops med aktörer inom AIK:s ungdomsverksamhet utvecklades ett kausalt loopdiagram för att visuellt beskriva sambanden mellan olika objektiva prestationsmått och subjektiva bedömningar. För att kvantifiera dessa samband användes Bayesianska nätverksmodeller, och med hjälp av do-kalkyl analyserades eventuell kausalitet. Dessutom genomfördes en känslighetsanalys för att undersöka hur starkt de objektiva prestationsmåtten påverkar de subjektiva utvärderingarna. Det kausala loopdiagrammet visade att passningsrelaterade variabler påverkar subjektiva bedömningar av teknik och taktik, medan andra mått som lyckade tacklingar och vunna frisparkar påverkar mentala och fysiska bedömningar. Samtidigt visade korrelationsmatrisen och känslighetsanalysen på svaga linjära samband mellan objektiva mått och subjektiva bedömningar. Trots detta betonas vikten av att använda kontextspecifika prestationsmått, och angreppssättet har potential att tillämpas inom andra idrotter.
Nyckelord
Talangidentifiering, Bayesianska nätverk, Kausalt loopdiagram, Känslighetsanalys.
 




















This page intentionally left blank.
 







Acknowledgments 

I want to thank my family and .. 

















This page intentionally left blank.
 
CONTENTS
1	Introduction	1
2	Background	3
3	Research Methodology	4
3.1	Design of Research Questions	4
3.2	Background Framework	4
3.3	Methodology Approach	5
4	Summary of Article	6
4.1	Results	6
4.2	Discussion	6
5	Fulfillment of Learning Outcomes	7
5.1	Scientific Knowledge and Methodology	7
5.2	Systematic Information Gathering	7
5.3	Handling Complex Questions	7
5.4	Planning and Execution	7
5.5	Clear Communication and Argumentation	8
5.6	Scientific, Social, and Ethical Assessments	8
5.7	Research and Development Readiness	8
6	Appended Paper	9
 



















This page intentionally left blank.
 







1 Introduction

Standard questionnaire instruments like the Big-5 provide reliable trait measurements but can be hard to apply in coaching, while other profiling for the athlete requires sports psychologists, which in many academies are not present [1]. The way coaches and football players communicate is central to performance development, tactical understanding, and team cohesion, and players differ in how they interpret instructions, respond to criticism, and react to motivational input [2]. Evidence from natural language processing indicates that short written exchanges can contain linguistic patterns associated with personality traits [3], and recent chatbot-based studies suggest machine-inferred scores can show meaningful agreement with established self-report measures [4], [5]. This thesis investigates whether short chatbot interactions can provide useful data for estimating Big Five-related communication tendencies within a football coaching environment.
 

 







2 Background
Standard questionnaire instruments like the Big-5 provide reliable trait measurements but can be hard to apply in coaching, while other profiling for the athlete requires sports psychologists, which in many academies are not present [1]. The way coaches and football players communicate is central to performance development, tactical understanding, and team cohesion, and players differ in how they interpret instructions, respond to criticism, and react to motivational input [2]. Evidence from natural language processing indicates that short written exchanges can contain linguistic patterns associated with personality traits [3], and recent chatbot-based studies suggest machine-inferred scores can show meaningful agreement with established self-report measures [4], [5]. This thesis investigates whether short chatbot interactions can provide useful data for estimating Big Five-related communication tendencies within a football coaching environment.
Although chatbot-based personality assessment has shown agreement with established measures in general populations [4], [5], it remains unclear whether short structured chats elicit communication-relevant language data from football players and whether derived estimates align with validated Big Five questionnaires in this applied setting. LLMs can be used as direct predictors or as data collection interface. The project adopts the second by performing trait-related estimation separately through linguistic modelling informed by prior feature-based work of a small sample of athletes [3].
 
3 Research Methodology
3.1	Design of Research Questions
AIK expressed their interest in understanding the relationship between their own subjective assessment ratings and the objective performance data. Therefore, the focus was to find an approach where the data could be analyzed in a way that reveals patterns, dependencies, and potential causal links between the two knowledge bases. A previous study was conducted to identify the relationship between them, but the findings suggested that playing minutes was associated in higher subjective grades. While this may reflect a coach’s trust in their player, it also raises concerns about bias reasoning in the assessment process. This highlighted the need for a more robust and systematic method of analysis. The same study explored the use of artificial intelligence, specifically Bayesian Network models, as a promising approach for uncovering hidden structures and capturing complex relationships in the data in an unsupervised setting. However, a clear understanding of the process behind the subjective assessment was still lacking, making it difficult to align them with objective data. To address this, we turned to previous research using system thinking and Causal Loop Diagrams to map out how components within a whole system as Talent identification influence one another. This supported the integration of subjective and objective insights in talent identification.
Based on this foundation, the following research questions were designed:
1.	How do subjective assesments relate to objective performance metrics?
2.	Can causal patterns be identified between subjective and objective metrics with Bayesian Networks?
3.	How can system-orientated tools like Causal Loop Diagrams support the understanding of talent idenfitication?
3.2	Background Framework
To develop the background section, a literature search was employed to ensure the inclusion of relevant and high-quality literature. Searches were conducted in PubMed, Web of Science, Google Scholar and International Journal of Sports Science & Coaching, as these databases cover a wide range of sports, technical, and interdisciplinary research. Additional research was provided to from my supervisor. The following keyword combinations were applied:
•	“machine learning*” AND “football*”
•	“artifical intelligence* AND “football*”
•	“talent*” AND “machine learning*”
•	“system thinking*” AND “sports*”
•	“talent identification*” AND “machine learning*
•	“bayessian network* AND “sports*”
 
•	“causal loop diagram*”
The initial search yielded approximately 10500 articles. To narrow the scope, inclusion criteria were applied:
•	Studies regarding machine learning, artifical intelligence and bayesian learning should been published after 2018.
•	Peer-reviewed
Some articles focusing on non-team sports were also included, not for their domain focus, but because they offered valuable explanations of theoretical concepts relevant to this study – particularly in areas such as system thinking, causal modeling, talent identification and machine learning.
The background section eventually included 53 research articles, selected based on their relevance, quality, and contribution to the understanding of talent identification in football and data-driven modeling approaches for unsupervised learning.
3.3	Methodology
This study adopted a mixed-methods approach to investigate the relationship between subjective assessments and objective performance metrics in youth football. Each method was selected to align with the study’s three research questions.
To capture domain expertise, a Causal Loop Diagram was developed through two workshops with AIK’s academy staff, including coaches, analyst, physios, head of analytics, and technical director. This system thinking tool was chosen for its ability to visualize feedback loops and dependencies within the talent identification system, addressing the third research question.
For the second research question, a Bayesian network was employed to model conditional dependencies and explore causal relationships. Explanatory data analysis revealed a non-normal distribution of the data, but Bayesian networks do not assume normality, making them a robust choice. A hybrid approach was used, inputs from both the diagram and structured learning of the dataset to integrate qualitative and quantitative insights. To further account for confounding variables when analyzing for causal links, do-calculus was applied.
Kendall correlation matrices and sensitivity analysis were used to address the first and third research questions, identifying associations and assessing the influence of performance metrics on subjective evaluations. Kendall’s method was selected for its robustness to outliers in the dataset.
Despite these strengths, there were some limitations. Due to the study exploring the relationship between two knowledge bases without having clear labeled target variables, supervised learning models such as Randon Forests or Neural Networks were excluded. These models require predefined labels, which were not applicable in this context. Instead, the focus was placed on unsupervised methods better suited for capturing hidden patterns and potential causal structures within the data.
 
Summary of Article
4.1	Results
The findings indicate a weak relationship between subjective assessments and objective performance metrics. There was no strong correlation between the metrics, with both the correlation matrix and the sensitivity analysis suggesting a highly intercorrelation of the subjective assessments. The Bayesian network and the Causal Loop Diagram shared similar relationships between the variables, but further analysis using do-calculus showed no clear causal link from objective performance metrics and subjective assessments.
4.2	Discussion
The findings expand on existing theories of non-linear talent development by showing that subjective assessments and objective performance metrics are only weakly connected, suggesting that traditional match statistics may not fully capture the subjective evaluations from coaches. This aligns with Wenger’s holistic approach and the ecological theory of affordance, and the CLD framework, where player development is shaped by the task- and environmental context. The integration of system thinking frameworks via Causal Loop Diagrams and causal modeling using Bayesian Networks and do-calculus bridges expert knowledge and data-driven perspectives, reinforcing the value of hybrid models in a complex domain like talent identification. While causal influence from objective data was limited, the approach demonstrates potential for refining performance metrics to better capture contextual player performance, with implications extending beyond football.
 
5	Fulfillment of Learning Outcomes
5.1	Scientific Knowledge and Methodology
A literature review was conducted to ensure the research aligns with established scientific knowledge in talent identification and data analysis. The study builds on current theories such as the ecological theory of affordance, functional semantics, and Constraints-Led Approach framework. Methodically, it combines system thinking tools like Causal Loop Diagrams with Bayesian Network models and do-calculus to model complex dependencies. The combination of which is novel in the research field of sports performance data. These methods were selected for their suitability in an unsupervised setting, detailed more in section II and III in my article but also in the methodology section in this research paper, which also explains why supervised models were excluded due to the absence of labeled target variables.
5.2	Systematic Information Gathering
The research followed a systematic and critical approach to collecting and integrating knowledge. Literature searches were conducted using databases such as PubMed, Web of Science, Google Scholar, and International Journal of Sports Science and Coaching, with additional research provided by the supervisor. Targeted keywords relating to system thinking, machine learning, talent identification, and football were used when literature searching on the databases. Additional knowledge was gathered through workshops and meetings with AIK. The literature research is not documented in my article but most of the information gathered can be found in the section II.
5.3	Handling Complex Questions
The study addresses the complex challenge of integrating subjective assessments with objective performance data in youth football, a domain mostly limited by subjective assessments and lacking data-informed evaluations. Despite the absence of clearly labeled targets, the research utilized unsupervised machine learning supported by expert-informed Causal Loop Diagrams to analyze dependencies and potential causal links. The use of system thinking methods is of relevance to team sports and talent development due to the inherent complexity and context dependency. This is documented in section II, III and IV.
5.4	Planning and Execution
The project was carried out according to a structured plan, starting with literature review and data collection, followed by explanatory data analysis, machine learning development, quantification of influence, and causal evaluations. The work was divided into clear phases aligned with the project’s timeline, allowing for feedback and adjustments along the way. Developing of the Causal Loop Diagram with AIK and implementing the Bayesian Network were completed within the scheduled period. These tasks are documented in section III.
 
5.5	Clear Communication and Argumentation
The research findings were communicated both orally during planned meetings, and in writing with clarity and language tailored to the intended audience. Tailoring was necessary to communicate the project with academic and domain experts. The written article presents a clear progression from the introduction and project’s aim to the findings and the discussion, while presenting well-supported arguments in the background and methodology sections, see sections from I to V.
ChatGPT was used to support grammar refinement and assist with programming tasks, including debugging, explanatory data analysis, and implementing the Bayesian network model.
5.6	Scientific, Social, and Ethical Assessments
The study acknowledges the scientific and ethical considerations of using AI to understand the relationship between objective performance metrics and subjective assessments in youth talent identification. Since the aim was not to replace coaches but to complement their evaluations, the approach was designed to include expert inputs throughout the process, particularly through the construction of the Causal Loop Diagrams. By integrating domain knowledge, the risk of excluding the social dimension of coaching was minimized. The ethical focus was therefore on ensuring AI-supported analysis respects human judgment rather than replacing it. In this project, AI was used strictly to explore conditional probabilities and patters in the dataset, not to select talented players. Therefore, the scientific considerations of AI, such as concerns about bias, were limited. The scientific, social, and ethical assessments are addressed in section V.

5.7	Research and Development Readiness
Through the development of Causal Loop Diagrams in collaboration with domain experts and the implementation of Bayesian Network models, the project shows the skills needed to engage in research and development work. The integration of expert knowledge, explanatory data analysis, and causal modeling reflects independent problem-solving, with workshops and validation processes included to ensure methodological rigor and practical relevance. As discussed in section V, the findings contribute to the growing research on combining subjective and objective metrics in talent identification, supporting future development in this area.
 
Appended Paper
Chat-Based Approach to Talent Identification in Youth Football
Dimitrios Katsoridas, Adam Darwich, Jonas Willén
Sports Technology
KTH Royal Institute of Technology Stockholm, Sweden
arinr@kth.se, darwich@kth.se, jwi@kth.se
 
Abstract — Effective talent identification can benefit football clubs through first-team progression or transfer fees. While previous studies have focused on physical, psychological, and technical abilities, football’s dynamic nature introduces challenges in talent identification due to the unpredictability of events. Furthermore, many variables rely on subjective assessments, which can introduce bias or inconsistent judgments. In collaboration with Sweden’s top- tier club AIK Fotboll, the possibility of combining subjective evaluation and objective performance metrics was investigated, specifically for U14 to U19 teams. Through a series of workshops with AIK’s youth football stakeholders, a causal loop diagram was developed to visually represent the relationship between various objective performance metrics and subjective assessments. Bayesian Network models were employed to quantify their relationship and do- calculus was applied to explore causality. Additionally, a sensitivity analysis was conducted to assess the influence of objective performance metrics on subjective assessments. The Causal Loop Diagram revealed that passing metrics play a role in subjective assessments of technique and tactic, while other metrics, such as tacklessuccess and foulswon, impact mental and physique evaluations. However, the correlation matrix and sensitivity analysis suggest a weak linear relationship between objective performance metrics and subjective assessments. Even though the findings suggest weak relationships between the two knowledge bases, they emphasize the importance of context-induced objective metrics, and this approach can be applied to any sport.

[Keywords — Talent identification, Causal Loop Diagram, Bayesian Networks, Causal Bayesian Networks, Sensitivity analysis]

I Introduction
In Fédération Internationale de Football Association’s (FIFA) analysis of the talent development ecosystem (FIFA, 2021), Chief of Global Football Development and former Arsenal FC head coach Arsène Wenger provided valuable insights into the various phases of youth football development. He emphasized the importance of a holistic approach to youth football education, describing talent development as non-linear. Wenger highlighted that football academies should focus on creating environments that nurture talent, not only as football players but also as individuals, ensuring their development as well-rounded human beings.

One essential element in building such an environment is the ability to recognize potential early. Identifying football talent at an early age allows for tailored training programs that cater to their individual needs and accelerate development (Williams & Reilly, 2000). Aligning talent identification with individualized development nurtures their athletic and personal needs, supporting overall well-being. This integrated approach resonates with Wenger´s emphasis on holistic education. It not only enhances player development but also provides significant financial benefits to clubs, either through first-team progression or transfer fees (Balliauw et al., 2022), (Williams & Reilly, 2000).

Studies assessing talent have primarily focused on variables such as motor competence, physique, anthropometric, technical ability, mentality, and psychosocial abilities as potential predictors of success (Fortin-Guichard et al., 2022). Further, the impact of culture and social environment plays an important role in promoting learning, development, and wellbeing (Sullivan et al., 2021; Vaughan et al., 2021). However, the dynamic of football environments presents challenges for talent identification due to the emergence of unpredictable events during development (Abbott et al., 2005). Many of the variables used for talent identification rely on the subjective knowledge and experience of experts and stakeholders, making them difficult to quantify. Wenger’s vision for a more holistic approach highlights the need for systems that integrate both qualitative assessments and quantitative indicators to better capture the complexity of talent identification in football. The disparity between expert-informed qualitative and quantifiable
 
indicators remains without a clear approach for translating between the two knowledge bases. These challenges are not unique to sports and are also prevalent in health policy research (Darwich et al., 2023; Moustaid et al., 2020).

This project is carried out in collaboration with AIK Football, one of Sweden’s top-tier clubs. The club is known for its structured youth academy and investments in talent development. Their expressed interest in combining subjective assessments with objective performance metrics makes them a suitable case for exploring new methods in talent identification, specifically for U14 to U19 teams.

I.I Aim
The project aimed to evaluate the possibility of developing a talent identification system for youth football players, aged between 14 – 19 years old, by combining qualitative expert assessments and quantitative performance data. The project sought to improve the accuracy of talent identification and deepen the understanding of how different types of data interact. To support this, the project will investigate the use of Causal Loop Diagrams to structure expert knowledge and Bayesian Network models to analyze causal relationships between variables. By bridging subjective assessments from coaches with objective performance data, the project aims to support expert- and data-informed talent identification.
II	Background
This chapter provides a deeper explanation of talent identification, its associated challenges, and AIK’s current development model. Additionally, the theoretical frameworks used in this project are outlined, highlighting data mining in sports, Bayesian Networks, and Causal Loop Diagrams.

II.I	Talent Identification
Talents, in any field, possess attributes that make them stand out amongst their peers and competitors. These attributes may stem from dedication, but some argue that talent is characterized by properties linked to genetics or is partly innate (Howe et al., 1998). In football, anthropometric and physiological properties have been suggested to be predictors of talent (Williams & Reilly, 2000). However, isolating talent properties to anthropometric or physiological without considering psychological abilities is unjustified, especially in a multidimensional sport as football (Pruna et al., 2018).

The conversion of talented football players into elite players involves four stages: detection, identification, development, and selection (Williams & Reilly, 2000; Pruna et al., 2018). Detection refers to the discovery of talents who are yet to be involved in football or have just started. Identification refers to the process of recognizing current players with the potential of becoming elite players. It involves an overall assessment of the player’s physical, psychological, physiological, technical, and sociological attributes over various periods. Development means players are provided with a suitable learning environment to maximize their potential. Lastly, selection is the ongoing process of identifying players who perform well enough to be selected into a squad or team. Football academies such as FC Barcelona’s La Masia or Ajax Football Academy are prime examples of highly successful clubs at every stage (Potter, 2024).
 
II.II	Challenges of Talent Identification
Throughout the stages of talent identification, considerable financial and human resources are required in the form of coaches, scouts, and other key stakeholders within a football organization (Fortin-Guichard et al., 2022). This resource demand is often unmanageable for some clubs, leading to talented players being recruited by resource-rich clubs.
A key challenge of early talent selection is the influence of biological maturation and relative age effect (RAE). Biological maturation refers to the development of tissues and progresses at different rates for everyone (Parr et al., 2020). RAE refers to the differences between the date of birth for the players categorized in the same chronological age, which can differ by up to 12 months (Huertas et al., 2019; Parr et al., 2020). As a result, youth players of the same chronological age can vary significantly in their level of biological maturation. This significant variation has been shown to influence talent identification, performance, and selection (Parr et al., 2020), as youth players who exhibit a physical advantage are more likely to be selected early in the development process. These players are typically born in the earlier months of the year, with those born between January and June being overrepresented (Huertas et al., 2019). Consequently, late-maturing players must display exceptional technical, tactical, and mental attributes for selection (Cumming et al., 2018). Those attributes may be beneficial in the long term in a sport like football, but research shows that few of those players are selected (Hill et al., 2020).

II.III	AIK Football
In 2017, the Swedish Football club AIK Football abandoned early talent selection policies in favor for a non-linear development model known as the Constraints-led approach (CLA) (Sullivan et al., 2021), recognizing that talent is dynamic and emerges over time. This decision was based on three strategic goals: to support the well-being of the child, to follow supporting documents from the United Nations Convention on the Rights of the Child and Swedish Sports Confederation, and secure the promotion of more youth players to participate in the under 16, under 17, and under 19 years teams and in the club’s senior teams (Sullivan et al., 2022). The CLA framework is based on the principles of ecological dynamics, emphasizing that talent emerges through interactions between the player and their environment, rather than viewing skill as an isolated trait. The framework identifies three categories of constraints that shape player development: Player constraints (e.g., physical aspects, psychological aspects), Task constraints (e.g., session design, game rules), and Environmental constraints (e.g., material aspects, social aspects) (Sullivan et al., 2021). These constraints continuously interact, creating a dynamic learning environment where talent is cultivated through adaptation and exploration. At the core of this approach is the concept of affordance, derived from ecological psychology, which refers to the action possibilities that an environment offers an individual based on their abilities (Gibson, 2015). AIK’s approach moves beyond static skill assessments, instead encouraging players to engage in wayfinding within football environments, where they continuously adapt to the performance landscape of constraints and opportunities (Woods et al., 2020). This aligns with the functional semantics of football, where skill is not an isolated ability but a dynamic process of interacting with teammates, opponents, and space in a meaningful way (Lopez-Felip & Turvey, 2017). By shifting from early talent selection to an ecological assessment
 
approach, AIK encourages players to recognize affordances and develop their football wayfinding abilities. Alongside the assessment shift, AIK has also invested in the collection of quantitative data related to player performance through EyeBall (Eyeball, 2025), a digital scouting platform that delivers match statistics from pre-recorded games. In parallel, players are subjectively evaluated in four categories: Physique, Technique, Tactic, and Mentality. After each game, coaches assign ratings between 1 and 4 in each category based on individual performance. These subjective assessments are stored in SoccerLab (SoccerLAB, 2025), a web-based performance management system widely used by professional football clubs and academics.

A previous study was conducted to define the relationship between AIK’s subjective assessment and the players’ quantitative actions during football games, and the conclusion was that minutes played were strongly correlated with a higher subjective assessment grade by AIK (Nyström, 2024). While playing minutes reflect a coach’s confidence in a player’s ability, it may reflect a biased talent assessment, as players with high playing minutes may be viewed as more talented amongst their teammates. Therefore, as of now, the subjective assessment by AIK and the available quantitative data have a poor and lacking relationship. To improve the accuracy of talent identification, research has shown that integrating multi- dimensional measurements of potential predictors with coaches’ subjective assessment is more effective than relying solely on subjective assessment or potential predictors (Fortin- Guichard et al., 2022; Sieghartsleitner et al., 2019).

II.IV	Data Mining in Sports
The increasing availability of sports data has introduced new possibilities for understanding performance and supporting more informed decision-making (Brefeld & Zimmermann, 2017). Through the process of data mining — extracting patterns and insights from datasets — it is now possible to move beyond subjective assessment and towards a more objective, data-driven approach. In many cases, artificial intelligence (AI)
— predicting outcomes in real-time — is used within data mining. Several current applications illustrate the integration of AI with sports. Formula 1 uses AI algorithms to enhance the tactical decisions during races (Restelli et al., 2020). Hawk-Eye and Goal-line technologies are systems informed by AI to model the position of the ball at a specific time-point in tennis and football (Hammes et al., 2022).

The approach to utilizing AI for recruitment and performance analysis is well established at the senior level (Beal et al., 2019). However, the implementation of AI at the youth level is not equally established. Across elite football academies in England, only around 3% of players make their debut in the highest senior league in England, and only 30% attain a professional contract (Cunningham, 2022). This indicates that conventional methods of talent identification are unreliable since accurately identifying talent is challenging due to the complex nature of development.

Recent studies in talent identification are increasingly using machine learning (ML) — predicting outcomes based on historical data — as their method for data mining. The rise of data collection in youth sports offers a promising opportunity to improve these processes. Football academies are collecting technical, physical, and even psychological metrics from youth athletes. These data can be used to train ML models to predict
 
potential talents. For instance, a study trained a One Class Support Vector Machine on a dataset from 14-year-old Finland male youth soccer players to detect possible elite players (i.e., those who signed for an academy at 16 years old) (Jauhiainen et al., 2019). The findings revealed that the most accurate model was achieved when measurements of technical skills, speed, and agility were used. Another study examined physiological and psychological factors affecting selection to regional age-grade rugby union squads for U16 and U18 players (Owen et al., 2022). In this study, a naïve Bayes model was used and correctly classified 67.55% of all players based on physiological factors and 62.26% based on psychological factors.

These studies highlight the growing role of ML models in enhancing the accuracy of talent identification by leveraging multidimensional performance indicators. This is made possible by the advancement of AI, which enables the development of predictive models using quantifiable performance indicators (Dindorf et al., 2024). By processing large volumes of data and data types, ML models can identify complex patterns and relationships, bridging the gap between subjective expert assessment and objective performance variables.
Before using the data for ML models, it is helpful to perform an explanatory data analysis to asses normality, linearity, and monotonicity within the dataset (Field, 2009). Visualizations such as Histograms (Wilks, 2019) and Correlation Matrixes (Field, 2009) provide valuable insights about the data. The Shapiro-Wilk test is also used to mathematically assess the normality of the distribution (Shapiro-Wilk, 2012). Histograms can be used to display the distribution of a single variable, and the optimal number of bins can be calculated using the Freedman-Diaconis rule (Jiang et al., 2023). If the shape resembles a bell curve, the data may be normally distributed. However, sports data tend to be non-normally distributed and contain outliers. These tendencies contribute to a non-linear relationship between the variables of the dataset. Conventional methods typically assume linearity and are therefore limited in handling such types of data structures (Nyström, 2024). Correlation Matrixes map the correlation coefficient between all the variables in a dataset. The coefficient ranges from -1 to 1, where -1 indicates a strong inverse correlation, 1 a strong direct correlation, and 0 no correlation. Correlation coefficients such as Pearson, Spearman, and Kendall can be used to measure the relationship between variables (Wilks, 2019). Spearman and Kendall are more robust to outliers and non-linearity compared to Pearson, and therefore more compatible with sports data. Shapiro-Wilks defines the null-hypothesis as the data being normally distributed. To evaluate this, the test calculates a p- value. If the p-value is less than 0.05, the null-hypothesis is
 
then be applied to new, unseen inputs to predict possible outputs. In some cases, the dataset does not consist of corresponding outputs. Therefore, the dataset is unlabeled and is referred to as unsupervised learning (Yazici et al., 2023). In unsupervised learning, the model’s task is to discover hidden patterns and structures in the unlabeled data. By doing so, it finds similarities between the inputs and clusters them based on the similarity. It can also be used to understand the relationship between the inputs.
Talent identification based on performance metrics and AIK’s subjective assessments, with unknown outputs, is an unsupervised learning problem. In this setting, the focus is on exploring the relationship between individual match statistics and the subjective assessment categories. To capture and analyze the relationship, Bayesian Network (BN) models (Lu et al., 2023) offer a powerful framework.
In general, a BN is a probabilistic model that captures conditional relationships among a set of variables to explain their joint probability. Each BN is visually represented by a Directed Acyclic Graph (DAG) (Lauritzen & Sheehan, 2003; Lu et al., 2023), which includes nodes and edges. Nodes represent random variables and edges indicate conditional dependencies from one variable to another, see Figure (1).

Figure 1. A simple DAG with Nodes and Edges of two events A and B.

The conditional probability between the nodes can theoretically be explained with the multiplication rule (Smith, 2015). Using Figure (1), the joint probability of two events A and B can be computed like this:

𝑃(𝐴 ∩ 𝐵) = 𝑃(𝐴|𝐵) ∙ 𝑃(𝐵) ⇔ 𝑃(𝐵 ∩ 𝐴) = 𝑃(𝐵|𝐴) ∙ 𝑃(𝐴)	(1)

𝑃(𝐴 ∩ 𝐵) or 𝑃(𝐵 ∩ 𝐴): The probability of A and B occurring, or vice versa.
𝑃(𝐴|𝐵) or 𝑃(𝐵|𝐴): The probability of A occurring, hence B or vice versa.

𝑃(𝐴) or 𝑃(𝐵): The probability of event A and B.

Since the probability of A and B occurring simultaneously is equivalent, the following can be derived from Eq. (1):
𝑃(𝐴 ∩ 𝐵) = 𝑃(𝐵 ∩ 𝐴)
⇒ 𝑃(𝐴|𝐵) ∙ 𝑃(𝐵) = 𝑃(𝐵|𝐴) ∙ 𝑃(𝐴)
 
rejected, indicating that the data is not normally distributed.

II.V	Bayesian Network Models
 
⇒ 𝑃(𝐴|𝐵) = 𝑃(𝐵|𝐴) ∙ 𝑃(𝐴)
𝑃(𝐵)
 
(2)
 

ML models are primarily used to predict outcomes based on historical data from specific domains such as medicine, healthcare, or economics (Gogas & Papadimitriou, 2021; Habehh & Gohel, 2021). These predictions can be estimated using supervised learning (Yazici et al., 2023). In supervised learning, the dataset consists of inputs and corresponding known outputs, collectively referred to as labeled data. A subset of the labelled data, known as the training set, is used to train the ML model. Through multiple iterations, the model creates a mapping of the inputs and outputs. Once trained, the model can
 
Eq. (2) is defined as the Bayes’ theorem (Smith, 2015). The theorem defines the posterior probability 𝑃(𝐴|𝐵) by using the likelihood 𝑃(𝐵|𝐴) multiplied by a prior 𝑃(𝐴), and normalizing it with 𝑃(𝐵). The posterior probability reflects the updated belief about A after observing B, with the belief being a probability between 0 and 1.



BNs use the multiplication rule recursively to build the full joint probability distribution over multiple variables of the network.
 
Given a DAG, the distribution of variables 𝑋1, 𝑋2, . . 𝑋𝑛 is factorized using:
𝑛
𝑃(𝑋1, 𝑋2, . . 𝑋𝑛) = 𝖦𝑃1𝑋𝑖|𝑃𝑎𝑟𝑒𝑛𝑡𝑠(𝑋𝑖)8	(3)
𝑖=1

In Eq. (3), 𝑃𝑎𝑟𝑒𝑛𝑡𝑠(𝑋𝑖) denotes the set of variables with directed edges pointing towards 𝑋𝑖, representing the variables that directly influence it. Once the joint probability is defined, integrating it with Bayes’ theorem makes it possible to compute posterior probabilities for inference tasks.

Using standard BNs to analyze the relationship between the data constitutes structured probabilistic learning rather than a causal analysis (Koski & Noble, 2012). In this framework, one can estimate the probability of a player receiving a high technique grade given high passing accuracy. While informative, it does not account for causal influences between variables. Concluding causal relationships requires interventions, which are made possible with do-calculus (Lu et al., 2023). This enables the external manipulation of a variable of interest rather than just observing it. Within do-calculus, a do-operator can be used to intervene on the variable passing and study the outcome of the technique grade. Mathematically, this is expressed as an interventional probability:

𝑃1(𝑇𝑒𝑐ℎ𝑛𝑖𝑞𝑢𝑒│𝑑𝑜(𝑃𝑎𝑠𝑠𝑖𝑛𝑔 = 𝑥)8	(4)

In cases where confounding variables exist (e.g., if training hours influences both passing and technique), the causal effect can be estimated using the backdoor formula (Pearl, 2000):

𝑃1(𝑇𝑒𝑐ℎ𝑛𝑖𝑞𝑢𝑒│𝑑𝑜(𝑃𝑎𝑠𝑠𝑖𝑛𝑔 = 𝑥)8
= F𝑃1(𝑇𝑒𝑐ℎ𝑛𝑖𝑞𝑢𝑒│𝑑𝑜(𝑃𝑎𝑠𝑠𝑖𝑛𝑔
𝑧
= 𝑥), 𝑇𝑟𝑎𝑖𝑛𝑖𝑛𝑔 = 𝑧8 ∙ 𝑃(𝑇𝑟𝑎𝑖𝑛𝑖𝑛𝑔 = 𝑧)	(5)

Eq. (5) marginalizes over the confounding variable Training, thereby isolating the causal effect of Passing on Technique.
The increasing application of Bayesian models in sports illustrates their potential to transform how probabilistic estimations are approached in performance analysis (Griffin et al., 2022; Santos-Fernandez et al., 2019). However, switching from a standard BN to a Causal Bayesian Network (CBN) enables causal inferences. This provides a more powerful framework for analyzing the relationship between subjective assessments and match statistics, which allows for a clearer interpretation of how variables influence player performance. CBNs can incorporate expert knowledge and beliefs as prior information. They are also capable of handling small datasets and managing uncertainty efficiently during structure learning. Additionally, they can work with non-normal data distributions (Korb et al., 2011; Lu et al., 2023).

II.VI	Causal Loop Diagrams
Health policies or economies can be regarded as large systems dependent on a multitude of factors, with intricate correlations between them. Each factor can influence others in complex ways, and understanding the connections between these factors is crucial for effectively managing or improving the system. This is where systems thinking proves as an invaluable framework for understanding complex systems. Systems thinking focuses on understanding the whole system rather than merely examining individual events (Haraldsson, 2021). It
 
allows for a better understanding of complex systems by identifying underlying patterns and connections between components within a system. In the context of football talent identification, this approach is valuable because human factors, team dynamics, and unpredictable events influence player development. An effective visual tool for representing complex systems is Causal Loop Diagrams (CLD). CLD can be used to define complex systems by representing multiple components and their causal relationship, often developed with inputs from domain experts (Barbrook-Johnson & Penn, 2022; Schoenenberger et al., 2021). CLD models are not dependent on probabilities or numerical data. Instead, they rely on qualitative knowledge. The involvement of experts adds valuable insights, making CLD a powerful methodology for mapping complex systems.

A CLD consists of nodes and edges, with edge polarity indicating the direction and type of influence one variable has on another. The polarity is either positive or negative. When two or more variables influence each other in a feedback structure, they either form a reinforcing (R) loop or a balanced
(B) loop, depending on the net effect of the interactions, Figure
(2) and (3)

Figure 2. A balanced loop between component X and Y. Where red indicates a negative effect and blue indicates a positive effect.

Figure 3. A reinforcing loop between component X and Y, where blue indicates a positive effect.



Creating CLD supports the mapping of parameters that influence performance in a youth football academy. This approach offers a structured way to identify the causal relationships. Similar methodology has been applied in predicting lower extremity injuries and assessing a football club’s performance (Salmon et al., 2020; Liveris et al., 2023). They also share a similar structure with BN and can be integrated. Each relationship in the CLD can serve as prior knowledge in a BN to increase its robustness and reliability to estimate posterior probabilities.
Amongst the existing platforms to create and visualize a CLD, web-based tool Kumu (Kumu, 2024) stands out for its ease of use. It offers a user-friendly interface for building CLD. The nodes can be defined and assigned polarity to their relationships. Kumu then automatically draws directed edges between the nodes. It also uses color coding to indicate whether the relationships are positive or negative. Reinforcing loops and balancing loops are easily labelled as well. The platform is well-suited for mapping complex systems in research.
 
III	Materials and Methods
The materials and methods used in this study were designed to explore the relationship between objective performance metrics and subjective assessments. The process began with setting up a programming environment, ensuring the correct packages and versions were installed for the project’s needs. Following this, the data preprocessing phase involved organizing, cleaning, and merging data from different sources to ensure suitability for data analysis. Afterward, a BN was constructed to represent the relationship between the various metrics, including edges derived from CLD, created in collaboration with AIK Fotboll. To refine the BN model, do-calculus was applied to transition from BN to CBN, enabling the estimation of causal effects between metrics while considering confounding variables. In addition, a sensitivity analysis was performed using the BN to quantify the influence of match statistics on subjective assessment ratings.

III.I	Programming Environment
Visual Studio Code (VSC, version 1.82.2) (Visual Studio Code, 2025) was chosen as the integrated development environment (IDE) for this project due to its strong support for Python. Python (version 3.12.10) was used as the programming language because it is widely supported by various libraries and tools. A virtual environment was created using venv (Venv, 2025) to ensure dependencies were isolated. Packages such as Numpy (version 2.2.4), Networkx (version 3.4.2), Pgmpy (version 0.1.26), Scikit-learn (version 1.6.1), Notebook (version 7.3.2), Ipykernel (version 6.29.5), Openpyxl (version 3.1.5), Scipy (version 1.15.2), and Pandas (version 2.2.3) were installed in the venv using pip (version 24.0) (Pip, 2025). These packages were specifically chosen because they provide essential functionality for numerical computation, data manipulation, and BN modeling. Numpy was used for numerical computation and array operations. Networkx enabled the construction and analysis of graph-based models, such as BN. Pgmpy provided functionality for building the BN, use of estimators for structure learning, and performing inferences on it. Pandas facilitates data manipulation and organization using its powerful DataFrame structure. Openpyxl was used to read
.xlsx files. Scipy provided the function to perform the Shapiro- Wilks test. Lastly, Notebook and Ipykernel allowed for the use of Jupyter notebooks for interactive analysis and visualizations. Finally, a text file named requirements.txt was generated using the command pip freeze > requirments.txt. The file lists all installed packages and their versions in the current virtual environment.

III.II	Data preprocessing
The data used in this project was previously collected by AIK’s Academy analysis through SoccerLab and EyeBall. The analyst provided the data as Excel (.xlsx) files, organized into two folders: One containing match statistic (Matches) and the other subjective assessments (Match Evaluation). The folders contained subfolders for age groups U14, U15, U16, U17, and U19. The Matches folder included quantitative stats from recorded games via EyeBall for players during season 2023/2024. The Match Evaluation folder included the subjective assessments of players in four categories — technique, tactic, mental, and physique — for the same season. The Matches subfolders contained .xlsx files, each with separate sheets for games recorded by Eyeball. Openpyxl was
 
used to read these files, and Pandas to compile them into a single dataset, aggregating all matches along with each player’s respective statistics for every game played. The dataset was then saved as matches_stats_2024.csv in the same directory as the project folder in VSC. The Match Evaluation subfolders contained .xlsx files with players’ name, the matches they had played, and their subjective grade for each category. The data in these files needed to be manually reorganized into a new
.xlsx file, with separate sheets compiled for each team. Once organized, Openpyxl was used to read each sheet in the file, as the data was provided in .xlsx format. Pandas was used to create a dataset with the subjective grades for every player. The dataset was then saved as match_evaluation_2024.csv in the same directory as the project folder in VSC. The datasets were saved as a Comma-Separated-Values file (CSV) due to their compatibility with Pandas.

The player names in the two datasets were spelled differently
— matches_stats_2024.csv used English characters, while match_evaluation_2024.csv used Swedish letters. To ensure consistency, all names were converted to English characters and lowercase. Additionally, the column name had different labels in each file, so they were renamed to name. The same was done for the column game, which also had inconsistent labels. Finally, the two datasets were merged into one dataset based on name and game using Pandas. This allowed for the subjective assessment to be combined with the corresponding match statistics, ensuring that the data was in a cleaned and standardized format for further analysis.
In the combined dataset, players who recorded zero minutes were excluded. Goalkeepers were removed due to insufficient match statistics. The columns minutesplayed, rating, minutes, backnumber, offsides, aerialduelsuccess, aerialdualtotal, groundduelssuccess,	groundduelstotal,	clearance, interventions, mistakes, and controlunder were removed by recommendation from AIK’s own analyst due to possible inconsistent data collection.

III.III	Data Analysis
To analyze the distribution of the metrics, the mean value of each metric across all matches was calculated and aggregated by player. This step helped reduce the variability of each player’s performance. Using this aggregated data, histograms were plotted for all variables to visually assess normality of each distribution and identify any potential skewness. To determine the optimal number of bins for the histograms, the Freedman-Diaconis rule was applied. This rule adapts to the data by both considering the spread and the number of observations, ensuring a more accurate and balanced representation of the distribution. To further investigate the relationship between the variables, the Kendall Correlation Matrix was used. This method was selected for its robustness against outliers and skewed data. Lastly, to confirm data normality, the Shapiro-Wilks test was employed. This statistical test provided a mathematical assessment, ensuring that the assumptions about the histograms were correct or not.

III.IV	CLD
Two workshops were conducted with the Head of Analysis, Technical Director, coaches, and physios from AIK’s Academy to introduce the concept of CLD and develop one. The first workshop provided an overview of CLD, with concrete examples for clarity. This session lasted for approximately two hours, with a 45-minute group exercise, where participants
 
were divided into two groups and tasked with sketching their own CLD on paper. The goal was to map the relationship between Matches and Match evaluation. In the second workshop, which lasted about one hour, participants finalized their CLD. Once the models were finalized, they were combined and digitized using Kumu. After digitization, a validation process was carried out, where the Head of Analysis of AIK reviewed the CLD, ensuring they accurately represented the relationships and processes discussed during the workshops.

III.V	V BN and CBN models
The preprocessed dataset was used for the BN model to avoid including potentially misleading data, such as cases where the players had participated in matches but missed either subjective evaluations or match statistics. Only columns with data types float64 or int64 were selected, as BN models require numerical input. The data was then discretized into four bins by default. However, for columns with fewer unique values, the number of bins was automatically reduced. This discretization step is essential for transforming continuous data into discrete categories to reduce the influence of noisy data. Edges were defined based on the CLD as a reference, which provided expert-derived causal relationships between variables. Due to the BN models’ acyclic characteristics, the graph structure cannot contain cycles. Therefore, the directions of the edges were carefully evaluated to determine the most appropriate causal relationship between the variables. For instance, adding the edge (technique, passesstotal) is allowed, but reversing it and adding it again would create a loop, which violates the acyclic property of BN models. As many edges from the CLD as possible were included, without forming loops. The edges were then stored in an array named edges.
To identify the optimal structure of the BN model, the Hill Climb Search algorithm was applied to the dataset (Andrews et al., 2018). This search strategy explores the possible network structure by performing local changes such as adding, removing, or reversing edges to maximize the scoring metric. The Bayesian Information Criterion (BIC) was then used to evaluate each candidate structure (Andrews et al., 2018). The combination of the Hill Climb Search algorithm and BIC enables efficient structure learning and results in an initial DAG that reflects the data-driven dependencies. As Hill Climb Search is a stochastic algorithm, it can produce different structures across runs due to random initialization and search paths. A fixed random seed — a value used to control randomness and ensure reproducibility — was not applied during structure learning. As a result, the structure obtained in the initial run was used, without comparing it to other seeds or models. The resulting edges were then extracted to construct the BN model. To incorporate expert knowledge, additional edges from the CLD were then added to the BN. These edges represent expert-informed causal assumptions that may not have been captured through data alone. The model was then fitted using Bayesian Estimation (BE). BE was chosen for its ability to integrate prior knowledge and handle sparse or missing data through Dirichlet priors, which is particularly valuable since the edges from the CLD may not be well supported by the available data. Some edges from the CLD were initially rejected due to the formation of cycles. Instead of discarding them, players with fewer than two games were excluded as a test. This filtering step successfully resolved the issue, allowing the model to be fitted. Lastly, the BN model was
 
plotted with a circular layout for clear visualization, allowing for direct comparison with the CLD.
To perform the necessary computations for transitioning from a BN to a CBN, a custom backdoor_adjustment function was created. This function included subroutines for identifying confounder variables and tracing causal paths. Some variables had many confounders, which increased computational complexity. Therefore, a subroutine was created to select only the top three confounders.
After constructing the BN and CBN, the models were tested separately. For the BN, a sensitivity analysis was conducted to measure the influence of match statistics on subjective match evaluations. A sensitivity analysis is a method used to assess how changes in evidence affect the targets (Ballester-Ripoll & Leonelli, 2022). In the context of BN, it helps to identify which features have the greatest impact on the target variables by measuring changes in their probability distribution. Each match statistic was treated as a feature, while the subjective match evaluations were considered as targets. The baseline probability for each target was calculated using the function VariableElimination from pgmpy without using a feature as a evidence. The same function was applied again, but this time introducing the features as evidence for the respective targets to calculate the shift in the probability distribution. The sensitivity was measured as the average difference between the shift and the baseline. This revealed how much the match statistics influenced the subjective grading.

For the CBN, the metrics passestotal and technique were selected to estimate the probability distribution of technique given passestotal, using the do-operator from previously described functions and subroutines. To minimize computational load, only two metrics were included in this estimation. Additionally, the top three confounding variables shared by these metrics were identified to explore potential underlying factors influencing the outcome of technique given passestotal.
IV.	Results
IV.I	Data preprocessing
The final dataset consists of 1391 rows and 56 columns, covering 106 players, with no missing values. Each row represents an individual game played by a specific player. Their subjective assessment grades and match statistics combine to 50 columns and are stored as float64. The remaining columns, like name, game, competition, opposition, position, and team, are of type object.

IV.II	Programming Environment
VSC with Python, together with eight imported Python libraries, constitutes the programming environment. Eight primary packages are imported for analysis, visualization, and modelling: Scipy, Pgmpy, Matplotlib, Scikit-learn, Seaborn, Numpy, Pandas, and Networkx. These, along with additional dependencies, are documented in the requirements.txt file. Lastly, the project is divided into three separate files: Two separate Jupyter notebook files, data_analysis.ipynb and bayesian_network.ipynb, and a Python script file named utils.py, where functions were defined and called when needed.
 
IV.III	Data Analysis
By first examining the histogram plots of the subjective assessment metrics, they clearly show that most players are graded with an average between 2-2.5 for each metric. The minority of the players have an average below or above 2-2.5 for the subjective assessments, and the red line slightly resembles a typical bell curve, indicating that they might be normally distributed, see Figure (4). As for the objective performance metrics, several of the histograms show noticeable skewness, either to the right or left. This strongly indicates that the data are not normally distributed, as the red line does not resemble a typical bell curve see Figure (4). However, the results of the Shapiro-Wilks test yield p-values less than 0.05 for all variables except passaccuracy. This result indicates that passaccuracy is the only variable that significantly does not deviate from normality, as the null hypothesis is not rejected. In contrast, the null hypothesis is rejected for the other variables and therefore confirms that they do not follow a normal distribution.
Continuing to examine the data analysis by studying the Kendall Correlation Matrix, the subjective assessment metrics, marked with bold fonts, show strong intercorrelation. The metric mental is positively linearly correlated with tactic, with a factor of approximately 0.65. This means that as mental grades increase, the grade for tactic increases with a factor of 0.65, see Figure (5). The Matrix shows a weak correlation between the subjective assessment grades and the objective performance metrics. For example, technique and passaccuracy are positively linearly correlated with a factor of approximately 0.1, see Figure (5). As for the objective performance metrics, the passing metrics show strong intercorrelation with a positive linear relationship, while passessindefensivethirdsuccess and shotsontarget have a negative linear correlation with a factor of approximately -0.2. This means that passing in the defensive third of the pitch, which is usually close to one's own goal, slightly decreases shots on the opponents’ goal by a factor of - 0.2.

IV.IV	CLD
The finished CLD results in a total of 31 nodes and 68 edges, see Figure (6). The four nodes in blue represent the subjective assessment metrics, while the grey ones are the objective performance metrics. Among the subjective metrics, Technique and Tactic are involved in the most edges, whereas Mental and Physique are involved in the least number of edges, with 9 and 6, respectively. Pass Accuracy is the most connected match statistic metric, appearing in 15 edges. There are also six reinforcing loops identified: R1 involves Pass Accuracy and Technique; R2 connects Pass Success and Pass Accuracy; R3 links Assist and Technique; R4 connects Pass Success and Technique; R5 and R6 involve Pass Accuracy, Pass Success, and Technique, see Figure (6).
 
IV.V	BN and CBN models
Following data filtering to address cyclic rejections, the dataset now consists of 1383 rows and 56 columns, covering 98 players, eight fewer than the previous dataset. A total of 105 edges were created in the model, of which 54 were derived from the CLD. The resulting BN model shows plenty of relationships, both internally among the qualitative and quantitative metrics, and to each other, see Figure (7). The subjective metrics technique and tactic have most of their relationship with passing metrics, as the arrows pointing to the metrics come from nodes related to different types of passing. As for the metrics mental and physic, their relationship with the objective performance metrics is primarily linked to variables that reflect physical and defensive actions. These include metrics like tacklesuccess, takeonssuccessful, recoveries, fouls, foulswon, redcards, yellowcards, and interception. The subjective assessment metrics also exhibit internal relationships, as reflected by directed edges within the network. Specifically, tactic is shown to influence technique, physic, and mental, while mental in turn influences both technique and physic. Similarly, internal relationships are observed among the objective performance metrics, particularly the passing metrics and shooting metrics, see Figure (7).

Figure (8) presents the features with their influence on each target variable, ranked by their average sensitivity value. For technique, the objective metrics with a sensitivity value over
0.1 were related to passing performance, including variables such as passessucces, passestotal, shortpassessuccess, and passessidewayssuccess. However, the features with the highest sensitivity values were the subjective metrics tactic and mental. Similarly, the metric tactic was most sensitive to passing- related features, such as passestotal, passessuccess, keypasses etc. In contrast to technique, the influence of mental and physic exceeded 0.7 and 0.4, respectively. A similar pattern is observed for mental and physique, where the subjective metrics exhibit the highest sensitivity values. However, tacklesuccess and recoveries are among the metrics with greater value than
0.1 for mental, while foulswon and takeonssuccesful are among the metrics exceeding 0.1 for physique. Metrics such as goalsscored, goalsown, assists, redcards, yellowcards, crossessuccess, and blockedshots exhibited no measurable influence on the subjective grading outcomes.
Table (1) presents the distribution of the variable technique under different interventions on passestotal, using do-calculus. For the lowest category, technique(0), the probability slightly decreases as the number of passes increases. The probability of the moderate technique categories, technique(1) and technique(2), becomes more likely as number of passes increases. For the highest category, technique(3), the probability fluctuates, showing no clear trend. Furthermore, the probability distributions of technique are similar across the interventions, suggesting that there is an equal chance of a player receiving any technique rating regardless of the number of passes completed. As for confounding variables, the top three shared confounding variables identified are shortpassestotal, passessuccess, and shortpassessuccess.
 
 

Figure 4. Histograms for each variable in the finalized dataset, aggregated by player. Each histogram illustrates the distribution of players’ average value per metric across all matches.
 
 
Figure 5. Kendall Correlation Matrix of all the variables in the finalized dataset, aggregated by player. The variables in bold font are the subjective assessment metrics, while the rest are the objective performance metrics.
 
 

Figure 6. The finalized CLD, with blue nodes representing the subjective assessment metrics and the grey ones the objective performance metrics, including six reinforcing loops: R1 involves Pass Accuracy and Technique; R2 connects Pass Success and Pass Accuracy; R3 links Assist and Technique; R4 connects Pass Success and Technique; R5 and R6 involve a combination of Pass Accuracy, Pass Success, and Technique.
 
 
Figure 7. A circular graph of the nodes and edges of the fitted BN model.
 
 
Figure 8. Results of the sensitivity analysis between match statistics and subjective match evaluation categories, based on the BN model.

	do(Passestotal(0))	do(Passestotal(1))	do(Passestotal(2))	do(Passestotal(3))
Technique(0)	26.85%	25.68%	25.25%	25.29%
Technique(1)	24.53%	24.80%	24.92%	24.91%
Technique(2)	24.62%	24.99%	25.06%	25.21%
Technique(3)	24.00%	24.53%	24.77%	24.59%
Table 1. Estimated probability distribution of technique under intervention do(passestotal), based on CBN model


 
V.	Discussion

Performing data analysis early in the process revealed the structure of the data and the correlation between them. Figure
(4) shows clear skewness and non-normality for nearly all metrics. This suggests that a small number of players tend to perform in an outlier fashion compared to the rest of the group.
 
However, skewness in defensive metrics such as interceptions or tacklestotal may reflect the performance of defensively orientated players, since they are more likely to engage in defensive actions. Similarly, skewness in offensive metrics such as passesinfinalthirdsuccess or keypasses may be explained by offensively orientated players, whose base position is typically higher up the pitch. This indicates that the observed skewness is likely driven by positional roles rather
 
than talent differences. The results from the Kendall Correlation Matrix clearly showed that the subjective grading metrics were strongly intercorrelated, but only weakly correlated with the match statistics, see Figure (5). The strong intercorrelations of the subjective grading metrics might indicate that coaches tend to rate players similarly across all categories. If a player receives a high technique grade, they are also more likely to be evaluated as tactically strong. The weak correlation between the subjective gradings and the match statistics suggests that objective performance metrics do not directly support the subjective assessments. This weak connection presents a potential disconnect between subjective assessments and objective performance metrics.

The finalized CLD captures AIK’s perceived qualitative structure of the relationship between objective performance metrics and the club’s subjective assessment categories, see Figure (6). Among the subjective evaluation metrics, Technique and Tactic are the most interconnected, indicating their central role in evaluating player performance. In contrast, Mental and Physique are less embedded in the CLD, which may reflect limited objective performance metrics that could potentially be connected to them. On the quantitative side, Pass Accuracy emerges as the most connected metric. This highlights its importance across both subjective assessments and performance metrics. Passing is a fundamental concept of football, serving as a primary means of ball progression. It may involve coordinated actions across the entire team or more limited interactions between a few players, particularly during transitional phases of play. This understanding aligns with the ecological concept of affordance and the theory of functional semantics, which are integrated in AIK’s assessment protocol. Since ball progression through passing requires the player to perceive and act upon opportunities within their environment, it is natural for AIK to evaluate a player’s passing ability as a key indicator of performance quality. This perspective is also reflected in the structure of the CLD, but also by the BN model visualization, see Figure (7). Similar variable relationships can be observed between the CLD and the BN model. Both highlight passing metrics as key metrics for evaluating technique and tactic. Likewise, defensive actions (e.g., tacklessuccess, interceptions) are tied to physique and mental in both the CLD and BN. This alignment between expert-driven assumptions and data-driven evidence reinforces the validity of the models and supports the integration of qualitative and quantitative insights.
The sensitivity analysis adds a quantitative layer by measuring the extent to which objective performance metrics influence subjective assessments. However, the impact of individual match statistics on the subjective gradings appears to be limited, as indicated by the relatively low sensitivity values, see Figure
(7). This is consistent with the result of the correlation matrix, which similarly suggests weak linear relationships between most match statistics and subjective evaluations. Additionally, the CBN reveals that intervening on the total number of passes to assess a player’s technique does not result in a strong relationship, see Table (1). The percentage differences between each level of technique grading remain relatively consistent regardless of the intervention on the total number of passes, suggesting a weak relationship between the two metrics. The CBN also revealed that passestotal is associated with several confounding variables, indicating that assessing a player’s technique grade solely based on the number of passes may lead to misleading conclusions. This highlights the importance of
 
accounting for interactions between variables when estimating causal effects.

While the findings suggest weak linear relationships and mostly with passing metrics, this approach may still be valuable. AIK’s assessment protocol, which incorporates functional semantic and affordance, highlights the need for creating context- induced objective match metrics. It is essential to have a clear definition of what constitutes good performance according to the club’s goals, and to develop objective metrics that align and reflect this definition. These metrics, tailored for the specific roles and contexts of players, may provide more meaningful insights into performance, addressing the limitations of their current objective metrics. A good approach to identify relevant variables would be to create CLDs for each subjective assessment metric. For instance, defining a CLD for physique requires careful consideration of which components to include. Potential variables may relate to anthropometric or physical performance measurements, but these are influenced by the biological maturation and RAE, especially for younger players. Therefore, it’s important to define variables such as a player’s maximal speed while considering the specific context in which the action occurs. For example, can a player execute high- intensity movements when pressing or attacking the space behind the defensive line. This is just an example of actions that study a player’s physique while also considering the context, and it’s not only applicable in football but also adapted for other sports. Further, utilizing BN models to examine causal relationships between components within a system, such as talent identification, offered the possibility to integrate both domain-specific expert knowledge and objective, data-driven insights through statistical analysis. However, using the Hill Climb Search method together with BIC yields a stochastic structured learning process. This means that the resulting network can vary between runs due to random initialization. To ensure reproducibility and consistency of results, a fixed random seed should be applied but revaluated when the dataset is updated or expanded, and the structure learning should be repeated to ensure the resulting model remains representative. It is also important to note that the available data for this project was limited to one season, with some players only having data from 2-3 games. Since ML models typically perform better with larger and more diverse datasets, future research should aim to expand the dataset across multiple seasons. This would provide the model with greater depth and variability, strengthening its capacity to draw more reliable conclusions.

This study employed ML, specifically Bayesian Networks and causal inference methods, to explore the relationship between subjective assessments and objective performance metrics in youth football. From a scientific perspective, the use of ML models requires careful consideration of data quality and potential bias. In this case, models were used solely to uncover conditional dependencies, not to predict or select talent, thus limiting the risk of overgeneralization. Ethically, the aim was to use data to support, not override, expert judgment. Coaches remained central throughout the process, especially in developing the CLD, ensuring that the use of ML respected practitioner expertise and values. Socially, the collaborative approach reinforced rather than diminished the role of human assessment in talent identification.
 
Overall, combining qualitative knowledge and quantitative metrics offers a hybrid approach to talent identification, which is often dominated by subjective assessments. In this project, the problem defined required an unsupervised learning approach, supported by various statistical analyses. However, further verification of the result is necessary to ensure validity and consistency of the findings, particularly if the approach is to be applied in a broader or more diverse context.

VI	Conclusion
This project aimed to explore the relationship between objective performance metrics and subjective assessments in football talent identification. The findings reveal a weak linear relationship between the two knowledge bases, but using more context-induced objective metrics, aligned with the club’s definition of good performance, may offer more relevant insights. This approach applies to any sport, but future research should aim to expand the dataset across multiple seasons and further investigate ways to improve the validity of the results.
VII	References
Abbott, A., Button, C., Pepping, G.-J., & Collins, D. (2005). Unnatural selection: Talent identification and development in sport. Nonlinear Dynamics, Psychology, and Life Sciences, 9, 61–88.
Andrews, B., Ramsey, J., & Cooper, G. F. (2018). Scoring Bayesian networks of mixed variables. International Journal of Data Science and Analytics, 6(1), 3–18. https://doi.org/10.1007/s41060-017-0085-7
Ballester-Ripoll, R., & Leonelli, M. (2022). You Only Derive Once (YODO): Automatic Differentiation for Efficient Sensitivity Analysis in Bayesian Networks.
Balliauw, M., Bosmans, J., & Pauwels, D. (2022). Does the quality of a youth academy impact a football player’s market value? Sport, Business and Management: An International Journal, 12(3), 269–283. https://doi.org/10.1108/SBM-02-2021-0011
Barbrook-Johnson, P., & Penn, A. S. (2022). Systems Mapping: How to build and use causal models of systems. Springer	International	Publishing. https://doi.org/10.1007/978-3-031-01919-7
Beal, R., Norman, T. J., & Ramchurn, S. D. (2019). Artificial intelligence for team sports: A survey. The Knowledge Engineering	Review,	34,	e28. https://doi.org/10.1017/S0269888919000225
Brefeld, U., & Zimmermann, A. (2017). Guest editorial: Special issue on sports analytics. Data Mining and Knowledge Discovery,	31(6),	1577–1579. https://doi.org/10.1007/s10618-017-0530-1
Cumming, S. P., Searle, C., Hemsley, J. K., Haswell, F., Edwards, H., Scott, S., Gross, A., Ryan, D., Lewis, J.,
White, P., Cain, A., Mitchell, S. B., & Malina, R. M. (2018). Biological maturation, relative age and self- regulation in male professional academy soccer players: A test of the underdog hypothesis. Psychology of Sport and	Exercise,	39,	147–153. https://doi.org/10.1016/j.psychsport.2018.08.007
Cunningham, S. (2022, January 7). 97% of Premier League academy players never play a minute in top flight, new analysis	reveals.	The	i	Paper. https://inews.co.uk/sport/football/premier-league- academy-players-figures-appearances-numbers- 1387302
 
Darwich, A. S., Boström, A.-M., Guidetti, S., Raghothama, J., & Meijer, S. (2023). Investigating the Connections Between Delivery of Care, Reablement, Workload, and Organizational Factors in Home Care Services: Mixed Methods Study. JMIR Human Factors, 10, e42283. https://doi.org/10.2196/42283
Dindorf, C., Bartaguiz, E., Gassmann, F., & Fröhlich, M. (Eds.). (2024). Artificial Intelligence in Sports, Movement, and Health. Springer Nature Switzerland. https://doi.org/10.1007/978-3-031-67256-9
Eyeball. (2025). https://www.eyeball.club/
Field, A. P. (2009). Discovering statistics using SPSS: And sex, drugs and rock “n” roll (3rd ed). SAGE Publications.
FIFA. (2021). Increase Global Competitiveness—An analysis of talent	development	ecosystem. Httpsdigitalhub.fifa.comm7536bd565b7c83aoriginalIn creasing-global-competitiveness-An-analysis-of-the- talent-development-ecosystem.pdf. (N.d.). (n.d.).
Fortin-Guichard, D., Huberts, I., Sanders, J., Van Elk, R., Mann,
D. L., & Savelsbergh, G. J. P. (2022). Predictors of selection into an elite-level youth football academy: A longitudinal study. Journal of Sports Sciences, 40(9), 984–999.
https://doi.org/10.1080/02640414.2022.2044128 Gibson, J. J. (2015). The Ecological Approach to Visual
Perception.
Gogas, P., & Papadimitriou, T. (2021). Machine Learning in Economics and Finance. Computational Economics, 57(1), 1–4. https://doi.org/10.1007/s10614-021-10094- w
Griffin, J. E., Hinoveanu, L. C., & Hopker, J. G. (2022). Bayesian modelling of elite sporting performance with large databases. Journal of Quantitative Analysis in Sports, 18(4), 253–268. https://doi.org/10.1515/jqas-2021-
0112
Habehh, H., & Gohel, S. (2021). Machine Learning in Healthcare. Current Genomics, 22(4), 291–300. https://doi.org/10.2174/1389202922666210705124359 Hammes, F., Hagg, A., Asteroth, A., & Link, D. (2022). Artificial Intelligence in Elite Sports—A Narrative Review of
Success Stories and Challenges. Frontiers in Sports and Active	Living,	4,	861466.
https://doi.org/10.3389/fspor.2022.861466
Haraldsson, H. V. (2021). Systems science and system thinking in practice: How to develop qualitative and numerical models for evolving understandings of challenges and responses to complex policies. Swedish Environmental Protection Agency (Naturvårdsverket).
Hill, M., Scott, S., Malina, R. M., McGee, D., & Cumming, S. P. (2020). Relative age and maturation selection biases in academy football. Journal of Sports Sciences, 38(11– 12),	1359–1367.
https://doi.org/10.1080/02640414.2019.1649524 Howe, M. J. A., Davidson, J. W., & Sloboda, J. A. (1998). Innate
talents: Reality or myth? Behavioral and Brain Sciences,	21(3),	399–407. https://doi.org/10.1017/S0140525X9800123X
Huertas, F., Ballester, R., Gines, H. J., Hamidi, A. K., Moratal, C., & Lupiáñez, J. (2019). Relative Age Effect in the Sport Environment. Role of Physical Fitness and Cognitive Function in Youth Soccer Players. International Journal of Environmental Research and Public	Health,	16(16),	2837.
https://doi.org/10.3390/ijerph16162837
Jauhiainen, S., Äyrämö, S., Forsman, H., & Kauppi, J.-P. (2019). Talent identification in soccer using a one-class support
 
vector machine. International Journal of Computer Science in Sport, 18(3), 125–136. https://doi.org/10.2478/ijcss-2019-0021
Jiang, T., Luo, S., Wang, D., Li, Y., Wu, Y., He, L., & Zhang, G. (2023). A new bin size index method for statistical analysis of multimodal datasets from materials characterization. Scientific Reports, 13(1). https://doi.org/10.1038/s41598-023-37969-2
Korb, K. B., Nicholson, A. E., Mirkin, B., Martinez, W. L.,
Martinez, A. R., Murtagh, F., Fang, K.-T., Li, R.,
Sudjianto, A., Husson, F., Lê, S., Pagès, J., Murrell, P., Mitra, S., Datta, S., Perkins, T., Michailidis, G., Fraser, K., Wang, Z., … Mitra, P. (2011). Bayesian Artificial Intelligence.
Koski, T. J. T., & Noble, J. (2012). A Review of Bayesian Networks and Structure Learning. Mathematica Applicanda,	40(1),	51–103. https://doi.org/10.14708/ma.v40i1.278
Kumu 101 | Kumu. (2024, July 31). https://docs.kumu.io/getting- started/kumu-101
Lauritzen, S. L., & Sheehan, N. A. (2003). Graphical Models for Genetic Analyses. Statistical Science, 18(4). https://doi.org/10.1214/ss/1081443232
Lopez-Felip, M. A., & Turvey, M. T. (2017). Desideratum for GUT: A functional semantics for sport. Human Movement	Science,	56,	169–172. https://doi.org/10.1016/j.humov.2017.05.002
Lu, Y., Zheng, Q., & Quinn, D. (2023). Introducing Causal Inference Using Bayesian Networks and do- Calculus. Journal of Statistics and Data Science Education, 31(1), 3–17. https://doi.org/10.1080/26939169.2022.2128118
Moustaid, E., Kornevs, M., Lindencrona, F., & Meijer, S. (2020). A System of Systems of Mental Health in Cities, Digging Deep into the Origins of Complexity. Administration and Policy in Mental Health and Mental Health Services Research, 47(6), 961–971. https://doi.org/10.1007/s10488-020-01035-0
Nyström, A. (2024). Ett system för talangutveckling inom ungdomsfotboll.
Owen, J., Owen, R., Hughes, J., Leach, J., Anderson, D., & Jones,
E. (2022). Psychosocial and Physiological Factors Affecting Selection to Regional Age-Grade Rugby Union Squads: A Machine Learning Approach. Sports, 10(3), 35. https://doi.org/10.3390/sports10030035
Parr, J., Winwood, K., Hodson-Tole, E., Deconinck, F. J. A., Hill,
J. P., Teunissen, J. W., & Cumming, S. P. (2020). The Main and Interactive Effects of Biological Maturity and Relative Age on Physical Performance in Elite Youth Soccer Players. Journal of Sports Medicine, 2020, 1–
11. https://doi.org/10.1155/2020/1957636
Pearl, J. (2000). CAUSALITY: MODELS, REASONING, AND INFERENCE.
pip—Pip		documentation	v25.0.1.	(2025). https://pip.pypa.io/en/stable/cli/pip/
Potter, N. (2024, September 13). The Best Football Academies in	Europe	2025.
https://internationalfootball.academy/the-best-football- academies-in-europe/
Pruna, R., Miñarro Tribaldos, L., & Bahdur, K. (2018). Player talent identification and development in football. Apunts. Medicina de l’Esport, 53(198), 43–46. https://doi.org/10.1016/j.apunts.2018.02.002
Restelli, M., Likmeta, A., Thesis, M., & Piccinotti, D. (2020). Open Loop Planning for Formula 1 Race Strategy identification.
 
Salmon, P. M., McLean, S., Dallat, C., Mansfield, N., Solomon, C., & Hulme, A. (2020). Human Factors and Ergonomics in Sport: Applications and Future Directions (P. M. Salmon, S. McLean, C. Dallat, N. Mansfield, C. Solomon, & A. Hulme, Eds.; 1st ed.). CRC Press. https://doi.org/10.1201/9781351060073
Santos-Fernandez, E., Wu, P., & Mengersen, K. L. (2019). Bayesian statistics meets sports: A comprehensive review. Journal of Quantitative Analysis in Sports, 15(4), 289–312. https://doi.org/10.1515/jqas-2018-
0106
Schoenenberger, L., Schmid, A., Tanase, R., Beck, M., & Schwaninger, M. (2021). Structural Analysis of System Dynamics Models. Simulation Modelling Practice and Theory,	110,	102333.
https://doi.org/10.1016/j.simpat.2021.102333 Sieghartsleitner, R., Zuber, C., Zibung, M., & Conzelmann, A.
(2019). Science or Coaches’ Eye? – Both! Beneficial Collaboration of Multidimensional Measurements and Coach Assessments for Efficient Talent Selection in Elite Youth Football.
Smith, G. (2015). Probability. In Essential Statistics, Regression, and Econometrics (pp. 99–137). Elsevier. https://doi.org/10.1016/B978-0-12-803459-0.00004-2
SoccerLAB. (2025). https://www.soccerlab.com/
Sullivan, M. O., Vaughan, J., Rumbold, J. L., & Davids, K. (2022). The Learning in Development Research Framework for sports organizations. Sport, Education and	Society,	27(9),	1100–1114. https://doi.org/10.1080/13573322.2021.1966618
Sullivan, M. O., Woods, C. T., Vaughan, J., & Davids, K. (2021). Towards a contemporary player learning in development framework for sports practitioners. International Journal of Sports Science & Coaching, 16(5),	1214–1222.
https://doi.org/10.1177/17479541211002335
THE SHAPIRO–WILK TEST FOR NORMALITY. (2012).
(n.d.). Retrieved April 12, 2025, from https://math.mit.edu/~rmd/46512/shapiro.pdf
Towards the Development of a System Dynamics Model for the Prediction of Lower Extremity Injuries. (2023). International Journal of Exercise Science, 16(3). https://doi.org/10.70252/OJBI8280
Vaughan, J., Mallett, C. J., Potrac, P., López-Felip, M. A., & Davids, K. (2021). Football, Culture, Skill Development and Sport Coaching: Extending Ecological Approaches in Athlete Development Using the Skilled Intentionality Framework. Frontiers in Psychology,	12,	635420.
https://doi.org/10.3389/fpsyg.2021.635420
Venv.		(2025).	Python	Documentation. https://docs.python.org/3/library/venv.html
Visual Studio Code. (2025). https://code.visualstudio.com/ Wilks, D. S. (2019). Empirical Distributions and Exploratory
Data Analysis. In Statistical Methods in the Atmospheric Sciences (pp. 23–75). Elsevier. https://doi.org/10.1016/B978-0-12-815823-4.00003-1
Williams, A. M., & Reilly, T. (2000). Talent identification and development in soccer. Journal of Sports Sciences, 18(9),	657–667.
https://doi.org/10.1080/02640410050120041
Woods, C. T., Rudd, J., Robertson, S., & Davids, K. (2020). Wayfinding: How Ecological Perspectives of Navigating Dynamic Environments Can Enrich Our Understanding of the Learner and the Learning Process
 
in Sport. Sports Medicine - Open, 6(1), 51. https://doi.org/10.1186/s40798-020-00280-9
Yazici, İ., Shayea, I., & Din, J. (2023). A survey of applications of artificial intelligence and machine learning in future mobile networks-enabled systems. Engineering Science and Technology, an International Journal, 44, 101455. https://doi.org/10.1016/j.jestch.2023.101455
 

 

























































TRITA – CBH-GRU-2026:034
Stockholm, Sweden 2026
www.kth.se
1
