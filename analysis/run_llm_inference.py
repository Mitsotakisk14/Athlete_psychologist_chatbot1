"""Run transcript-only judgment, then correlate with BFI ground truth."""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt
from dotenv import load_dotenv
from openai import OpenAI

from correlate_bfi import correlate_all, export_results_csv
from judge_big_five import BFI_DOMAINS, judge_big_five_from_transcript

ROOT = Path(__file__).resolve().parent.parent
ANALYSIS_DIR = Path(__file__).resolve().parent
DEFAULT_DATA = ANALYSIS_DIR / "data" / "sessions.csv"
DEFAULT_OUTPUT = ANALYSIS_DIR / "output"


def _load_judgments(path: Path) -> list[dict]:
    records = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def _run_judge(
    client: OpenAI,
    model: str,
    n_runs: int,
    data_path: Path,
    out_path: Path,
) -> list[dict]:
    with data_path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=";"))

    records: list[dict] = []
    with out_path.open("w", encoding="utf-8") as out:
        for row in rows:
            if row.get("status") != "completed":
                continue
            transcript = row.get("transcript") or ""
            if not transcript.strip():
                continue
            bfi_raw = row.get("bfi_scores") or ""
            if not bfi_raw.strip():
                print(f"Skip {row['session_id'][:8]}: missing bfi_scores", file=sys.stderr)
                continue

            judgment = judge_big_five_from_transcript(
                transcript,
                client=client,
                model=model,
                n_runs=n_runs,
            )
            record = {
                "session_id": row["session_id"],
                "llm_big_five_judgment": judgment["llm_big_five_judgment"],
                "bfi_scores": json.loads(bfi_raw),
            }
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
            records.append(record)
            print(f"Judged {row['session_id'][:8]}...")
    return records


def _plot_correlations(judgments: list[dict], path: Path) -> None:
    fig, axes = plt.subplots(1, 5, figsize=(20, 4))
    for i, domain in enumerate(BFI_DOMAINS):
        x = [j["bfi_scores"][domain] for j in judgments]
        y = [j["llm_big_five_judgment"][domain]["score"] for j in judgments]
        axes[i].scatter(x, y)
        axes[i].set_title(domain.replace("_", " ")[:18])
        axes[i].set_xlabel("BFI-2-S (ground truth)")
        axes[i].set_ylabel("LLM judgment")
        axes[i].set_xlim(1, 5)
        axes[i].set_ylim(1, 5)
        axes[i].plot([1, 5], [1, 5], "--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()


def main() -> None:
    load_dotenv(ROOT / ".env")
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("Set OPENAI_API_KEY in .env at project root.")

    parser = argparse.ArgumentParser(
        description="Transcript-only LLM Big Five judgment vs BFI-2-S ground truth.",
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=DEFAULT_DATA,
        help="Path to semicolon CSV (default: analysis/data/sessions.csv).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Directory for judgments/correlation outputs (default: analysis/output).",
    )
    parser.add_argument("--model", default="gpt-4o")
    parser.add_argument("--n-runs", type=int, default=3)
    parser.add_argument(
        "--skip-judge",
        action="store_true",
        help="Only correlate/plot using existing judgments.jsonl in --output-dir.",
    )
    parser.add_argument(
        "--no-plot",
        action="store_true",
        help="Skip scatter plot (useful for small exploratory runs).",
    )
    args = parser.parse_args()

    data_path = args.data.resolve()
    output_dir = args.output_dir.resolve()
    if not data_path.is_file() and not args.skip_judge:
        raise SystemExit(f"Missing data file: {data_path}")

    output_dir.mkdir(parents=True, exist_ok=True)
    judgments_path = output_dir / "judgments.jsonl"

    if args.skip_judge:
        if not judgments_path.is_file():
            raise SystemExit(f"Missing {judgments_path}")
        judgments = _load_judgments(judgments_path)
    else:
        print(f"Data: {data_path}")
        print(f"Output: {output_dir}")
        client = OpenAI(api_key=api_key)
        judgments = _run_judge(
            client,
            args.model,
            args.n_runs,
            data_path,
            judgments_path,
        )

    if not judgments:
        raise SystemExit("No judgments to analyze.")

    corr_rows = correlate_all(judgments)
    (output_dir / "correlation_report.json").write_text(
        json.dumps(corr_rows, indent=2),
        encoding="utf-8",
    )
    export_results_csv(judgments, output_dir / "results.csv")

    print(f"\nN = {len(judgments)}")
    print(f"{'Domain':22} {'Spearman rho':>12} {'p':>8} {'Pearson r':>12} {'p':>8}")
    for r in corr_rows:
        print(
            f"{r['domain']:22} {r['spearman_rho']:+.3f}      {r['spearman_p']:.3f}   "
            f"{r['pearson_r']:+.3f}      {r['pearson_p']:.3f}"
        )

    if not args.no_plot:
        _plot_correlations(judgments, output_dir / "bfi_llm_correlation.png")

    print(f"\nWrote:\n  {judgments_path}\n  {output_dir / 'correlation_report.json'}")
    print(f"  {output_dir / 'results.csv'}")
    if not args.no_plot:
        print(f"  {output_dir / 'bfi_llm_correlation.png'}")


if __name__ == "__main__":
    main()
