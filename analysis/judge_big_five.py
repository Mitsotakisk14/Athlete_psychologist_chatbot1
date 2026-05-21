"""Transcript-only Big Five judgment. Never pass bfi_scores or user_traits here."""
from __future__ import annotations

import json
import statistics
from typing import Any, Literal

from openai import OpenAI

BFI_DOMAINS = (
    "extraversion",
    "agreeableness",
    "conscientiousness",
    "negative_emotionality",
    "open_mindedness",
)

Confidence = Literal["low", "medium", "high"]

SCENARIOS = [
    {
        "n": 1,
        "field": "preparation_and_responsibility_style",
        "main": "conscientiousness",
        "secondary": "open_mindedness",
    },
    {
        "n": 2,
        "field": "emotional_response_to_pressure",
        "main": "negative_emotionality",
        "secondary": "agreeableness",
    },
    {
        "n": 3,
        "field": "openness_to_new_coaching_methods",
        "main": "open_mindedness",
        "secondary": "conscientiousness",
    },
    {
        "n": 4,
        "field": "tactical_reflection_and_learning_style",
        "main": "open_mindedness",
        "secondary": "conscientiousness",
    },
    {
        "n": 5,
        "field": "conflict_and_trust_style",
        "main": "agreeableness",
        "secondary": "extraversion",
    },
    {
        "n": 6,
        "field": "leadership_and_visibility_preference",
        "main": "extraversion",
        "secondary": "conscientiousness",
    },
]

JUDGE_SYSTEM_PROMPT = """You are a research assistant performing text-based Big Five judgment from a coach–athlete chatbot interview transcript.

Rules:
- Judge ONLY from the athlete's answers in the transcript below.
- Do NOT use BFI-2-S or any questionnaire data (you do not have access to it).
- Do NOT diagnose or claim true personality.
- Output exploratory machine-judged estimates for correlation with self-report later.
- If evidence is weak or missing for a domain, use score 3 and confidence "low".
- Use evidence from multiple answers when possible.
- Keep each evidence string short; quote or paraphrase only the athlete's words.
- Scoring: 1=very low, 2=low, 3=mixed/moderate, 4=high, 5=very high evidence of that trait in the text.

Trait guidance:
- extraversion: speaking up, leading, encouraging others, visibility, directness, energy.
- agreeableness: cooperation, respect, trust, listening, compromise, constructive disagreement.
- conscientiousness: preparation, routines, responsibility, reliability, planning, role clarity.
- negative_emotionality: worry, frustration, embarrassment, anger, stress sensitivity, difficulty regaining control.
- open_mindedness: curiosity, tactical reflection, openness to new methods/roles, flexibility, experimentation.

Return STRICT JSON with this exact top-level key and structure:
{
  "llm_big_five_judgment": {
    "extraversion": {"score": int, "confidence": "low"|"medium"|"high", "evidence": str},
    "agreeableness": {"score": int, "confidence": "low"|"medium"|"high", "evidence": str},
    "conscientiousness": {"score": int, "confidence": "low"|"medium"|"high", "evidence": str},
    "negative_emotionality": {"score": int, "confidence": "low"|"medium"|"high", "evidence": str},
    "open_mindedness": {"score": int, "confidence": "low"|"medium"|"high", "evidence": str}
  }
}"""


def format_transcript_for_judge(transcript_json: str) -> str:
    """Athlete answers paired with preceding coach scenario question."""
    messages = json.loads(transcript_json)
    blocks: list[str] = []
    scenario_idx = 0
    last_assistant = ""

    for msg in messages:
        role = msg.get("role")
        content = (msg.get("content") or "").strip()
        if not content:
            continue
        if role == "assistant":
            last_assistant = content
        elif role == "user":
            scenario_idx += 1
            meta = SCENARIOS[scenario_idx - 1] if scenario_idx <= len(SCENARIOS) else None
            if meta:
                header = (
                    f"--- Scenario {meta['n']}: {meta['field']} "
                    f"(main target: {meta['main']}; secondary: {meta['secondary']}) ---"
                )
            else:
                header = f"--- Extra user turn {scenario_idx} ---"
            blocks.append(
                f"{header}\nCoach scenario: {last_assistant}\nAthlete answer: {content}"
            )
            last_assistant = ""

    return "\n\n".join(blocks)


def _validate_judgment(data: dict[str, Any]) -> dict[str, Any]:
    root = data.get("llm_big_five_judgment")
    if not isinstance(root, dict):
        raise ValueError("Missing llm_big_five_judgment")
    for domain in BFI_DOMAINS:
        item = root.get(domain)
        if not isinstance(item, dict):
            raise ValueError(f"Missing domain {domain}")
        score = item.get("score")
        conf = item.get("confidence")
        if not isinstance(score, int) or not (1 <= score <= 5):
            raise ValueError(f"Invalid score for {domain}: {score}")
        if conf not in ("low", "medium", "high"):
            raise ValueError(f"Invalid confidence for {domain}: {conf}")
        if not isinstance(item.get("evidence"), str):
            raise ValueError(f"Missing evidence for {domain}")
    return data


def _average_judgments(runs: list[dict[str, Any]]) -> dict[str, Any]:
    """Average integer scores; conservative confidence; evidence from nearest run."""
    averaged: dict[str, Any] = {"llm_big_five_judgment": {}}
    order = {"low": 0, "medium": 1, "high": 2}

    for domain in BFI_DOMAINS:
        scores = [r["llm_big_five_judgment"][domain]["score"] for r in runs]
        mean_score = statistics.mean(scores)
        rounded = max(1, min(5, round(mean_score)))
        confs = [r["llm_big_five_judgment"][domain]["confidence"] for r in runs]
        min_conf = min(confs, key=lambda c: order[c])
        best_run = min(
            runs,
            key=lambda r: abs(r["llm_big_five_judgment"][domain]["score"] - mean_score),
        )
        evidence = best_run["llm_big_five_judgment"][domain]["evidence"]
        averaged["llm_big_five_judgment"][domain] = {
            "score": rounded,
            "score_mean_raw": mean_score,
            "confidence": min_conf,
            "evidence": evidence,
            "n_runs": len(runs),
        }
    return averaged


def judge_big_five_from_transcript(
    transcript_json: str,
    *,
    client: OpenAI,
    model: str = "gpt-4o",
    n_runs: int = 3,
    temperature: float = 0.3,
) -> dict[str, Any]:
    """
    Transcript-only Big Five judgment.

    Do not pass bfi_scores, bfi_answers, or user_traits.
    """
    athlete_text = format_transcript_for_judge(transcript_json)
    if not athlete_text.strip():
        raise ValueError("No athlete answers in transcript")

    user_content = (
        "Interview transcript (athlete answers only, with scenario labels):\n\n"
        f"{athlete_text}"
    )

    runs: list[dict[str, Any]] = []
    for _ in range(n_runs):
        response = client.chat.completions.create(
            model=model,
            temperature=temperature,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": JUDGE_SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
        )
        raw = json.loads(response.choices[0].message.content or "{}")
        runs.append(_validate_judgment(raw))

    return _average_judgments(runs)
