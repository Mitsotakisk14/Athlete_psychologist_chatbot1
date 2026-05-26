# Appendices

<!-- Paste after Section VI (Conclusion). Labels: Appendix A, B, C. -->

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

---

## Appendix B — Backend process-block diagram

Figure B.1 shows the main `AthleteChatbotV1` process-block chain (classify user message → moderate if needed → extract six `user_traits` → completion check → next scenario question). The first-message branch and moderation short-circuit are omitted for clarity. Source: `app/chatbots/athlete/chatbot.py`; image file: `backend_process_blocks.png` (or architecture export used in the thesis figures folder).

*[Insert Figure B.1 here in Word.]*

---

## Appendix C — Web application screenshots

Five screenshots document the participant-facing UI (mobile layout): (C.1) consent screen, (C.2) demographics/context fields, (C.3) BFI-2-S questionnaire, (C.4) chatbot interview, (C.5) completion or export step. They are placed in the appendix so the main text stays within word limits; Methods (Section III.B) uses **Figure 1** as a single overview of the flow.

*[Insert Figures C.1–C.5 here in Word, in order, with short captions.]*
