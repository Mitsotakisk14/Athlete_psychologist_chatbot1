"""Ground-truth comparison. BFI scores are never used in judge_big_five."""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from scipy.stats import pearsonr, spearmanr

from judge_big_five import BFI_DOMAINS

OUTPUT_DIR = Path(__file__).resolve().parent / "output"


def correlate_all(judgments: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Spearman and Pearson per BFI domain across participants."""
    rows: list[dict[str, Any]] = []
    n = len(judgments)
    if n < 3:
        return rows

    for domain in BFI_DOMAINS:
        actual = [float(j["bfi_scores"][domain]) for j in judgments]
        predicted = [float(j["llm_big_five_judgment"][domain]["score"]) for j in judgments]
        sp_r, sp_p = spearmanr(actual, predicted)
        pe_r, pe_p = pearsonr(actual, predicted)
        rows.append({
            "domain": domain,
            "n": n,
            "spearman_rho": float(sp_r),
            "spearman_p": float(sp_p),
            "pearson_r": float(pe_r),
            "pearson_p": float(pe_p),
        })
    return rows


def export_results_csv(judgments: list[dict[str, Any]], path: Path) -> None:
    """Long-format CSV for thesis appendix."""
    fieldnames = [
        "session_id",
        "domain",
        "bfi_score",
        "llm_score",
        "llm_confidence",
        "llm_evidence",
    ]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for record in judgments:
            sid = record["session_id"]
            for domain in BFI_DOMAINS:
                item = record["llm_big_five_judgment"][domain]
                writer.writerow({
                    "session_id": sid,
                    "domain": domain,
                    "bfi_score": record["bfi_scores"][domain],
                    "llm_score": item["score"],
                    "llm_confidence": item["confidence"],
                    "llm_evidence": item["evidence"],
                })
