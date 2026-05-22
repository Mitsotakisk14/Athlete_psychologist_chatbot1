"""
Exploratory subgroup: correlate existing LLM judgments vs BFI by transcript word count.

Does not call the API or modify output/judgments.jsonl or main correlation_report.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt

from correlate_bfi import correlate_all, export_results_csv
from judge_big_five import BFI_DOMAINS

ANALYSIS_DIR = Path(__file__).resolve().parent
DATA_PATH = ANALYSIS_DIR / "data" / "sessions.csv"
OUTPUT_DIR = ANALYSIS_DIR / "output"
DEFAULT_JUDGMENTS = OUTPUT_DIR / "judgments.jsonl"


def user_word_count(transcript_json: str) -> int:
    messages = json.loads(transcript_json)
    return sum(
        len(m.get("content", "").split())
        for m in messages
        if m.get("role") == "user"
    )


def load_word_counts(sessions_path: Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    with sessions_path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter=";"):
            transcript = row.get("transcript") or ""
            if row.get("status") == "completed" and transcript.strip():
                counts[row["session_id"]] = user_word_count(transcript)
    return counts


def load_judgments(path: Path) -> list[dict]:
    records = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def filter_by_words(
    judgments: list[dict],
    word_counts: dict[str, int],
    min_words: int,
) -> tuple[list[dict], list[dict]]:
    included = []
    excluded = []
    for record in judgments:
        sid = record["session_id"]
        wc = word_counts.get(sid)
        if wc is None:
            excluded.append({**record, "user_words": None})
            continue
        if wc > min_words:
            included.append({**record, "user_words": wc})
        else:
            excluded.append({**record, "user_words": wc})
    return included, excluded


def _plot_correlations(judgments: list[dict], path: Path, title_suffix: str) -> None:
    fig, axes = plt.subplots(1, 5, figsize=(20, 4))
    fig.suptitle(title_suffix, fontsize=11)
    for i, domain in enumerate(BFI_DOMAINS):
        x = [j["bfi_scores"][domain] for j in judgments]
        y = [j["llm_big_five_judgment"][domain]["score"] for j in judgments]
        axes[i].scatter(x, y)
        axes[i].set_title(domain.replace("_", " ")[:18])
        axes[i].set_xlabel("BFI-2-S")
        axes[i].set_ylabel("LLM judgment")
        axes[i].set_xlim(1, 5)
        axes[i].set_ylim(1, 5)
        axes[i].plot([1, 5], [1, 5], "--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()


def _print_table(label: str, corr_rows: list[dict]) -> None:
    print(f"\n{label}")
    if not corr_rows:
        print("  (too few participants for correlation)")
        return
    print(f"{'Domain':22} {'Spearman rho':>12} {'p':>8} {'Pearson r':>12} {'p':>8}")
    for r in corr_rows:
        print(
            f"{r['domain']:22} {r['spearman_rho']:+.3f}      {r['spearman_p']:.3f}   "
            f"{r['pearson_r']:+.3f}      {r['pearson_p']:.3f}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Subgroup BFI vs LLM correlations by user word count (no API).",
    )
    parser.add_argument(
        "--min-words",
        type=int,
        default=100,
        help="Include participants with strictly more than this many user words (default: 100)",
    )
    parser.add_argument("--judgments", type=Path, default=DEFAULT_JUDGMENTS)
    parser.add_argument("--sessions", type=Path, default=DATA_PATH)
    parser.add_argument("--no-plot", action="store_true", help="Skip subgroup scatter PNG")
    parser.add_argument(
        "--compare-all",
        action="store_true",
        help="Also print correlations for the full sample in judgments.jsonl",
    )
    args = parser.parse_args()

    if not args.judgments.is_file():
        raise SystemExit(f"Missing {args.judgments}")
    if not args.sessions.is_file():
        raise SystemExit(f"Missing {args.sessions}")

    word_counts = load_word_counts(args.sessions)
    all_judgments = load_judgments(args.judgments)
    included, excluded = filter_by_words(all_judgments, word_counts, args.min_words)

    suffix = f"words_gt{args.min_words}"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    meta = {
        "filter": f"user_words > {args.min_words}",
        "n_included": len(included),
        "n_excluded": len(excluded),
        "n_total_judgments": len(all_judgments),
        "included_sessions": [
            {
                "session_id": j["session_id"],
                "session_id_short": j["session_id"][:8],
                "user_words": j["user_words"],
            }
            for j in included
        ],
        "excluded_sessions": [
            {
                "session_id": j["session_id"],
                "session_id_short": j["session_id"][:8],
                "user_words": j["user_words"],
            }
            for j in excluded
        ],
    }

    print(f"Filter: user word count > {args.min_words}")
    print(f"Included: {len(included)} | Excluded: {len(excluded)} | Total: {len(all_judgments)}")
    if included:
        print("Included:", ", ".join(f"{j['session_id'][:8]}({j['user_words']}w)" for j in included))
    if excluded:
        print("Excluded:", ", ".join(
            f"{j['session_id'][:8]}({j['user_words']}w)" if j["user_words"] is not None else j["session_id"][:8]
            for j in excluded
        ))

    if args.compare_all:
        _print_table(f"Full sample (N={len(all_judgments)})", correlate_all(all_judgments))

    if len(included) < 3:
        print("\nSubgroup has fewer than 3 participants; correlations not computed.", file=sys.stderr)
        meta_path = OUTPUT_DIR / f"subgroup_{suffix}_meta.json"
        meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print(f"Wrote {meta_path}")
        raise SystemExit(1)

    corr_rows = correlate_all(included)
    report = {**meta, "correlations": corr_rows}
    report_path = OUTPUT_DIR / f"correlation_report_{suffix}.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    csv_path = OUTPUT_DIR / f"results_{suffix}.csv"
    export_results_csv(
        [{k: v for k, v in j.items() if k != "user_words"} for j in included],
        csv_path,
    )

    _print_table(f"Subgroup (N={len(included)}, words > {args.min_words})", corr_rows)

    if not args.no_plot:
        plot_path = OUTPUT_DIR / f"bfi_llm_correlation_{suffix}.png"
        _plot_correlations(
            [{k: v for k, v in j.items() if k != "user_words"} for j in included],
            plot_path,
            f"Subgroup: user words > {args.min_words} (N={len(included)})",
        )
        print(f"\nWrote:\n  {report_path}\n  {csv_path}\n  {plot_path}")
    else:
        print(f"\nWrote:\n  {report_path}\n  {csv_path}")


if __name__ == "__main__":
    main()
