"""
Export thesis supplements without overwriting main analysis outputs.

Writes only new files under analysis/output/.
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
from datetime import datetime
from pathlib import Path
from typing import Any, Callable

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import kendalltau, pearsonr, spearmanr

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


def parse_timestamp(value: str | None) -> datetime | None:
    if not value or not value.strip():
        return None
    text = value.strip().replace(" ", "T", 1)
    if text.endswith("+00"):
        text = text[:-3] + "+00:00"
    return datetime.fromisoformat(text)


def _summary_stats(values: list[float]) -> dict[str, float | int]:
    if not values:
        return {"n": 0}
    return {
        "n": len(values),
        "mean": statistics.mean(values),
        "sd": statistics.stdev(values) if len(values) > 1 else 0.0,
        "min": min(values),
        "max": max(values),
    }


def load_judgments(path: Path) -> list[dict[str, Any]]:
    records = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def load_session_meta(sessions_path: Path) -> dict[str, dict[str, Any]]:
    meta: dict[str, dict[str, Any]] = {}
    with sessions_path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter=";"):
            sid = row["session_id"]
            created = parse_timestamp(row.get("created_at"))
            completed = parse_timestamp(row.get("completed_at"))
            minutes = None
            if created and completed:
                minutes = (completed - created).total_seconds() / 60.0
            words = user_word_count(row.get("transcript") or "") if row.get("transcript") else 0
            meta[sid] = {
                "status": row.get("status"),
                "user_words": words,
                "completion_minutes": minutes,
            }
    return meta


def export_descriptives(
    judgments: list[dict[str, Any]],
    session_meta: dict[str, dict[str, Any]],
    output_dir: Path,
) -> None:
    bfi_by_domain: dict[str, list[float]] = {d: [] for d in BFI_DOMAINS}
    llm_by_domain: dict[str, list[float]] = {d: [] for d in BFI_DOMAINS}
    word_counts: list[float] = []
    completion_mins: list[float] = []
    per_participant: list[dict[str, Any]] = []

    for record in judgments:
        sid = record["session_id"]
        for domain in BFI_DOMAINS:
            bfi_by_domain[domain].append(float(record["bfi_scores"][domain]))
            llm_by_domain[domain].append(float(record["llm_big_five_judgment"][domain]["score"]))
        sm = session_meta.get(sid, {})
        wc = float(sm.get("user_words") or 0)
        word_counts.append(wc)
        cm = sm.get("completion_minutes")
        if cm is not None:
            completion_mins.append(float(cm))
        per_participant.append({
            "session_id": sid,
            "session_id_short": sid[:8],
            "user_words": wc,
            "completion_minutes": cm,
            **{f"bfi_{d}": record["bfi_scores"][d] for d in BFI_DOMAINS},
            **{f"llm_{d}": record["llm_big_five_judgment"][d]["score"] for d in BFI_DOMAINS},
        })

    summary = {
        "n_judgments": len(judgments),
        "bfi_scores": {d: _summary_stats(bfi_by_domain[d]) for d in BFI_DOMAINS},
        "llm_scores": {d: _summary_stats(llm_by_domain[d]) for d in BFI_DOMAINS},
        "user_word_count": _summary_stats(word_counts),
        "completion_minutes": _summary_stats(completion_mins),
        "per_participant": per_participant,
    }

    json_path = output_dir / "descriptives_summary.json"
    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    csv_path = output_dir / "descriptives_summary.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["variable", "mean", "sd", "min", "max", "n"])
        for source, block in [("bfi", summary["bfi_scores"]), ("llm", summary["llm_scores"])]:
            for domain in BFI_DOMAINS:
                s = block[domain]
                writer.writerow([f"{source}_{domain}", s["mean"], s["sd"], s["min"], s["max"], s["n"]])
        for label in ("user_word_count", "completion_minutes"):
            s = summary[label]
            if s.get("n", 0) > 0:
                writer.writerow([label, s["mean"], s["sd"], s["min"], s["max"], s["n"]])

    print(f"Wrote {json_path}\nWrote {csv_path}")


def bootstrap_ci(
    x: np.ndarray,
    y: np.ndarray,
    stat_fn: Callable[[np.ndarray, np.ndarray], float],
    n_boot: int = 5000,
    seed: int = 42,
) -> tuple[float, float] | None:
    n = len(x)
    if n < 3:
        return None
    rng = np.random.default_rng(seed)
    samples: list[float] = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, n)
        if len(np.unique(idx)) < 3:
            continue
        try:
            samples.append(float(stat_fn(x[idx], y[idx])))
        except Exception:
            continue
    if len(samples) < 100:
        return None
    low, high = np.percentile(samples, [2.5, 97.5])
    return float(low), float(high)


def matched_domain_correlations(
    judgments: list[dict[str, Any]],
    n_boot: int,
) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    n = len(judgments)
    if n < 3:
        return rows

    for domain in BFI_DOMAINS:
        x = np.array([float(j["bfi_scores"][domain]) for j in judgments])
        y = np.array([float(j["llm_big_five_judgment"][domain]["score"]) for j in judgments])

        sp_r, sp_p = spearmanr(x, y)
        pe_r, pe_p = pearsonr(x, y)
        kt_tau, kt_p = kendalltau(x, y)

        row: dict[str, Any] = {
            "domain": domain,
            "n": n,
            "comparison": "bfi_vs_llm_same_domain",
            "spearman_rho": float(sp_r),
            "spearman_p": float(sp_p),
            "pearson_r": float(pe_r),
            "pearson_p": float(pe_p),
            "kendall_tau": float(kt_tau),
            "kendall_p": float(kt_p),
        }
        sp_ci = bootstrap_ci(x, y, lambda a, b: spearmanr(a, b).statistic, n_boot=n_boot)
        pe_ci = bootstrap_ci(x, y, lambda a, b: pearsonr(a, b).statistic, n_boot=n_boot)
        kt_ci = bootstrap_ci(x, y, lambda a, b: kendalltau(a, b).statistic, n_boot=n_boot)
        if sp_ci:
            row["spearman_rho_ci_95"] = list(sp_ci)
        if pe_ci:
            row["pearson_r_ci_95"] = list(pe_ci)
        if kt_ci:
            row["kendall_tau_ci_95"] = list(kt_ci)
        rows.append(row)
    return rows


def kendall_cross_trait_matrix(judgments: list[dict[str, Any]]) -> dict[str, Any]:
    n = len(judgments)
    matrix: list[list[dict[str, Any]]] = []
    for bfi_domain in BFI_DOMAINS:
        row_cells: list[dict[str, Any]] = []
        x = [float(j["bfi_scores"][bfi_domain]) for j in judgments]
        for llm_domain in BFI_DOMAINS:
            y = [float(j["llm_big_five_judgment"][llm_domain]["score"]) for j in judgments]
            tau, p = kendalltau(x, y)
            row_cells.append({
                "bfi_domain": bfi_domain,
                "llm_domain": llm_domain,
                "kendall_tau": float(tau),
                "kendall_p": float(p),
                "n": n,
            })
        matrix.append(row_cells)
    return {
        "n": n,
        "bfi_domains": list(BFI_DOMAINS),
        "llm_domains": list(BFI_DOMAINS),
        "matrix": matrix,
        "note": "Cell (bfi_i, llm_j): Kendall tau across participants.",
    }


DOMAIN_PLOT_LABELS = {
    "extraversion": "Extraversion",
    "agreeableness": "Agreeableness",
    "conscientiousness": "Conscientiousness",
    "negative_emotionality": "Negative\nemotionality",
    "open_mindedness": "Open-\nmindedness",
}


def plot_domain_means_sd(judgments: list[dict[str, Any]], path: Path) -> None:
    """Grouped BFI vs LLM means with SD error bars and LLM−BFI labels."""
    n = len(judgments)
    bfi_means: list[float] = []
    bfi_sds: list[float] = []
    llm_means: list[float] = []
    llm_sds: list[float] = []
    diffs: list[float] = []

    for domain in BFI_DOMAINS:
        bfi = [float(j["bfi_scores"][domain]) for j in judgments]
        llm = [float(j["llm_big_five_judgment"][domain]["score"]) for j in judgments]
        bm = statistics.mean(bfi)
        lm = statistics.mean(llm)
        bfi_means.append(bm)
        llm_means.append(lm)
        bfi_sds.append(statistics.stdev(bfi) if n > 1 else 0.0)
        llm_sds.append(statistics.stdev(llm) if n > 1 else 0.0)
        # Round means first so labels match Table 1 (e.g. extraversion −0.06).
        diffs.append(round(lm, 2) - round(bm, 2))

    x = np.arange(len(BFI_DOMAINS))
    width = 0.36
    fig, ax = plt.subplots(figsize=(10.5, 4.8))
    ax.bar(
        x - width / 2,
        bfi_means,
        width,
        yerr=bfi_sds,
        label="BFI-2-S",
        color="#2a6f97",
        capsize=4,
        error_kw={"linewidth": 0.9, "ecolor": "0.2"},
        zorder=2,
    )
    ax.bar(
        x + width / 2,
        llm_means,
        width,
        yerr=llm_sds,
        label="LLM judge",
        color="#94d2bd",
        capsize=4,
        error_kw={"linewidth": 0.9, "ecolor": "0.2"},
        zorder=2,
    )

    for i, diff in enumerate(diffs):
        y_top = max(bfi_means[i] + bfi_sds[i], llm_means[i] + llm_sds[i]) + 0.10
        ax.plot(
            [x[i] - width / 2, x[i] + width / 2],
            [y_top, y_top],
            color="0.35",
            linewidth=0.8,
            zorder=3,
        )
        ax.text(
            x[i],
            y_top + 0.05,
            f"{diff:+.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            color="#bc4749" if diff < 0 else "#2a6f97",
            zorder=4,
        )

    ax.set_xticks(x)
    ax.set_xticklabels([DOMAIN_PLOT_LABELS[d] for d in BFI_DOMAINS])
    ax.set_ylabel("Score (1–5)")
    ax.set_ylim(1, 5.45)
    ax.legend(frameon=False, loc="upper left")
    ax.set_title(f"Domain means with 1 SD error bars (N={n})")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Wrote {path}")


def plot_domain_raw_points(judgments: list[dict[str, Any]], path: Path) -> None:
    """Paired strip plot: raw BFI/LLM points, mean marks, LLM−BFI labels (no SD bars)."""
    n = len(judgments)
    rng = np.random.default_rng(42)
    offset = 0.18
    jitter = 0.06

    bfi_means: list[float] = []
    llm_means: list[float] = []
    diffs: list[float] = []
    bfi_all: list[list[float]] = []
    llm_all: list[list[float]] = []

    for domain in BFI_DOMAINS:
        bfi = [float(j["bfi_scores"][domain]) for j in judgments]
        llm = [float(j["llm_big_five_judgment"][domain]["score"]) for j in judgments]
        bm = statistics.mean(bfi)
        lm = statistics.mean(llm)
        bfi_means.append(bm)
        llm_means.append(lm)
        diffs.append(round(lm, 2) - round(bm, 2))
        bfi_all.append(bfi)
        llm_all.append(llm)

    x = np.arange(len(BFI_DOMAINS))
    fig, ax = plt.subplots(figsize=(10.5, 4.8))

    for i in range(len(BFI_DOMAINS)):
        xb = x[i] - offset + rng.uniform(-jitter, jitter, size=n)
        xl = x[i] + offset + rng.uniform(-jitter, jitter, size=n)
        for j in range(n):
            ax.plot(
                [xb[j], xl[j]],
                [bfi_all[i][j], llm_all[i][j]],
                color="0.75",
                linewidth=0.7,
                zorder=1,
            )
        ax.scatter(
            xb,
            bfi_all[i],
            s=36,
            color="#2a6f97",
            alpha=0.85,
            edgecolors="white",
            linewidths=0.4,
            zorder=2,
            label="BFI-2-S" if i == 0 else None,
        )
        ax.scatter(
            xl,
            llm_all[i],
            s=36,
            color="#94d2bd",
            alpha=0.9,
            edgecolors="0.3",
            linewidths=0.4,
            zorder=2,
            label="LLM judge" if i == 0 else None,
        )
        ax.scatter(
            [x[i] - offset],
            [bfi_means[i]],
            marker="_",
            s=220,
            color="#1b4f72",
            linewidths=2.2,
            zorder=3,
        )
        ax.scatter(
            [x[i] + offset],
            [llm_means[i]],
            marker="_",
            s=220,
            color="#1b7a5a",
            linewidths=2.2,
            zorder=3,
        )

    for i, diff in enumerate(diffs):
        y_top = max(max(bfi_all[i]), max(llm_all[i])) + 0.18
        ax.plot(
            [x[i] - offset, x[i] + offset],
            [y_top, y_top],
            color="0.35",
            linewidth=0.8,
            zorder=3,
        )
        ax.text(
            x[i],
            y_top + 0.05,
            f"{diff:+.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            color="#bc4749" if diff < 0 else "#2a6f97",
            zorder=4,
        )

    ax.set_xticks(x)
    ax.set_xticklabels([DOMAIN_PLOT_LABELS[d] for d in BFI_DOMAINS])
    ax.set_ylabel("Score (1–5)")
    ax.set_ylim(1, 5.45)
    ax.legend(frameon=False, loc="upper left")
    ax.set_title(f"Individual scores with mean marks (N={n})")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Wrote {path}")


def plot_correlation_bars(corr_rows: list[dict[str, Any]], path: Path) -> None:
    domains = [r["domain"] for r in corr_rows]
    rhos = [r["spearman_rho"] for r in corr_rows]
    labels = [d.replace("_", "\n") for d in domains]

    fig, ax = plt.subplots(figsize=(10, 4))
    colors = ["#2a6f97" if r >= 0 else "#bc4749" for r in rhos]
    ax.bar(labels, rhos, color=colors)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_ylim(-1, 1)
    ax.set_ylabel("Spearman rho (BFI vs LLM)")
    ax.set_title(f"Matched-domain correlations (N={corr_rows[0]['n']})")
    for i, r in enumerate(rhos):
        ax.text(i, r + (0.04 if r >= 0 else -0.08), f"{r:+.2f}", ha="center", fontsize=9)
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Wrote {path}")


def plot_kendall_heatmap(cross: dict[str, Any], path: Path) -> None:
    bfi_domains = cross["bfi_domains"]
    llm_domains = cross["llm_domains"]
    data = np.array([
        [cell["kendall_tau"] for cell in row]
        for row in cross["matrix"]
    ])

    fig, ax = plt.subplots(figsize=(8, 6))
    im = ax.imshow(data, vmin=-1, vmax=1, cmap="RdBu_r", aspect="auto")
    ax.set_xticks(range(len(llm_domains)))
    ax.set_yticks(range(len(bfi_domains)))
    ax.set_xticklabels([d.replace("_", "\n") for d in llm_domains], rotation=45, ha="right")
    ax.set_yticklabels([d.replace("_", "\n") for d in bfi_domains])
    ax.set_xlabel("LLM judgment domain")
    ax.set_ylabel("BFI-2-S domain")
    ax.set_title(f"Kendall tau cross-trait matrix (N={cross['n']})")
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            ax.text(j, i, f"{data[i, j]:+.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(im, ax=ax, label="Kendall tau")
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()
    print(f"Wrote {path}")


def export_correlation_bundle(
    judgments: list[dict[str, Any]],
    output_dir: Path,
    prefix: str,
    n_boot: int,
    bar_plot_name: str,
    heatmap_name: str,
) -> None:
    corr_rows = matched_domain_correlations(judgments, n_boot=n_boot)
    cross = kendall_cross_trait_matrix(judgments)

    report = {
        "sample_label": prefix,
        "n": len(judgments),
        "matched_domain_correlations": corr_rows,
        "kendall_cross_trait": cross,
        "ci_method": f"bootstrap_percentile_{n_boot}_resamples",
    }
    report_path = output_dir / f"correlation_report_with_ci_{prefix}.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Wrote {report_path}")

    cross_path = output_dir / f"kendall_cross_trait_{prefix}.json"
    cross_path.write_text(json.dumps(cross, indent=2), encoding="utf-8")
    print(f"Wrote {cross_path}")

    if corr_rows:
        plot_correlation_bars(corr_rows, output_dir / bar_plot_name)
        plot_kendall_heatmap(cross, output_dir / heatmap_name)


def main() -> None:
    parser = argparse.ArgumentParser(description="Export thesis supplement tables and figures.")
    parser.add_argument("--judgments", type=Path, default=DEFAULT_JUDGMENTS)
    parser.add_argument("--sessions", type=Path, default=DATA_PATH)
    parser.add_argument("--bootstrap", type=int, default=5000)
    parser.add_argument("--include-subgroup", action="store_true", help="Also export words>100 bundle")
    parser.add_argument("--min-words", type=int, default=100)
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    judgments = load_judgments(args.judgments)
    session_meta = load_session_meta(args.sessions)

    print("=== Descriptives ===")
    export_descriptives(judgments, session_meta, OUTPUT_DIR)
    plot_domain_means_sd(judgments, OUTPUT_DIR / "bfi_llm_means_sd.png")
    plot_domain_raw_points(judgments, OUTPUT_DIR / "bfi_llm_raw_points.png")

    print("\n=== Main sample correlations + figures ===")
    export_correlation_bundle(
        judgments,
        OUTPUT_DIR,
        prefix="main",
        n_boot=args.bootstrap,
        bar_plot_name="correlation_bars_main.png",
        heatmap_name="correlation_heatmap_kendall.png",
    )

    if args.include_subgroup:
        from correlate_subgroup import filter_by_words, load_word_counts

        word_counts = load_word_counts(args.sessions)
        included, _ = filter_by_words(judgments, word_counts, args.min_words)
        clean = [{k: v for k, v in j.items() if k != "user_words"} for j in included]
        if len(clean) >= 3:
            print(f"\n=== Subgroup words>{args.min_words} (N={len(clean)}) ===")
            export_correlation_bundle(
                clean,
                OUTPUT_DIR,
                prefix=f"words_gt{args.min_words}",
                n_boot=args.bootstrap,
                bar_plot_name=f"correlation_bars_words_gt{args.min_words}.png",
                heatmap_name=f"correlation_heatmap_kendall_words_gt{args.min_words}.png",
            )
        else:
            print("Subgroup too small; skipped.", file=__import__("sys").stderr)


if __name__ == "__main__":
    main()
