"""Step 1: validate sessions.csv (transcript focus). BFI checked separately."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent / "data" / "sessions.csv"

BFI_KEYS = (
    "extraversion",
    "agreeableness",
    "conscientiousness",
    "negative_emotionality",
    "open_mindedness",
)


def user_turn_stats(transcript_json: str) -> tuple[int, int]:
    if not transcript_json.strip():
        return 0, 0
    messages = json.loads(transcript_json)
    user_messages = [m for m in messages if m.get("role") == "user"]
    word_count = sum(len(m.get("content", "").split()) for m in user_messages)
    return len(user_messages), word_count


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--data",
        type=Path,
        default=DEFAULT_DATA,
        help="Path to semicolon CSV (default: analysis/data/sessions.csv).",
    )
    parser.add_argument(
        "--show-bfi",
        action="store_true",
        help="Show BFI ground-truth columns (researcher audit only; not LLM input).",
    )
    args = parser.parse_args()
    data_path = args.data.resolve()

    if not data_path.is_file():
        raise SystemExit(f"Missing data file: {data_path}")

    with data_path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))

    print(f"File: {data_path}")
    print(f"Rows: {len(rows)}")
    print(f"Status counts: {dict(Counter(r.get('status', '') for r in rows))}")
    print(f"Age ranges: {dict(Counter(r.get('age_range', '') for r in rows))}")
    print()

    if args.show_bfi:
        header = (
            f"{'session':10} {'status':10} {'age':10} {'user_msgs':9} {'words':6} "
            + " ".join(f"{k[:4]:>5}" for k in BFI_KEYS)
        )
    else:
        header = f"{'session':10} {'status':10} {'age':10} {'user_msgs':9} {'words':6}"
    print(header)
    print("-" * len(header))

    issues: list[str] = []
    bfi_ok = 0
    word_counts: list[int] = []
    for row in rows:
        sid = (row.get("session_id") or "")[:8]
        status = row.get("status") or ""
        age = (row.get("age_range") or "")[:10]
        n_msgs, n_words = user_turn_stats(row.get("transcript") or "")
        word_counts.append(n_words)

        if (row.get("bfi_scores") or "").strip():
            bfi_ok += 1
        else:
            issues.append(f"{sid}: missing bfi_scores (needed for correlation only)")

        if status != "completed":
            issues.append(f"{sid}: status={status}")
        if n_msgs == 0:
            issues.append(f"{sid}: no user messages in transcript")

        if args.show_bfi:
            bfi = json.loads(row["bfi_scores"]) if (row.get("bfi_scores") or "").strip() else {}
            scores = " ".join(
                f"{bfi.get(k, float('nan')):5.2f}" if k in bfi else "  nan" for k in BFI_KEYS
            )
            print(f"{sid:10} {status:10} {age:10} {n_msgs:9} {n_words:6} {scores}")
        else:
            print(f"{sid:10} {status:10} {age:10} {n_msgs:9} {n_words:6}")

    has_traits = sum(1 for r in rows if (r.get("user_traits") or "").strip())
    print()
    if word_counts:
        mean_w = sum(word_counts) / len(word_counts)
        print(
            f"User words: min={min(word_counts)}, max={max(word_counts)}, "
            f"mean={mean_w:.1f} (n={len(word_counts)})"
        )
    print(f"Rows with user_traits (coaching profile): {has_traits}/{len(rows)}")
    print(
        f"Ground truth present (bfi_scores): {bfi_ok}/{len(rows)} "
        "— used ONLY in correlate_bfi.py, never in LLM judge."
    )

    if issues:
        print("\nIssues:")
        for item in issues:
            print(f"  - {item}")
    else:
        print("\nNo blocking issues for transcript-only LLM judge + BFI correlation.")


if __name__ == "__main__":
    main()
