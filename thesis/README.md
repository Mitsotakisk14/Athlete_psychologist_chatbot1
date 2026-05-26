# Thesis writing workspace

**Title:** Chat-Based Communication Profiling for Football Coaching Support  
**Author:** Dimitrios Katsoridas  
**Language:** English  
**Program:** Master's Sports Technology, KTH  

## Word targets

| Part | Initial target | Hard maximum |
|------|----------------|--------------|
| Appended paper (`draft/paper/`) | ~6,000 | 8,000 |
| Thesis body (Chapters 1–5) | ~3,000 | 4,000 |
| Front matter (abstracts, etc.) | ~500 | — |

Track progress in `THESIS_WORD_COUNT.md`.

## File map

| File | Purpose |
|------|---------|
| `CONTEXT.md` | Frozen facts, numbers, ethics — **@ mention when drafting** |
| `REFERENCES.md` | Bibliography and `[CITE: …]` placeholders |
| `SKELETON.md` | Thesis wrapper outline (Ch 1–5) |
| `draft/` | Chapter drafts (one file per chapter) |
| `draft/paper/` | Appended article (~6,000 words) |
| `figures/FIGURE_LIST.md` | Figures copied from `analysis/output/` |

## Recommended writing order

1. Fill gaps in `CONTEXT.md` and `REFERENCES.md`
2. **Paper:** Methods → Results → Discussion → Introduction → Conclusion → Abstract
3. **Thesis:** Ch 3 Methodology → Ch 4 Summary → Ch 1–2 → Ch 5 Learning Outcomes
4. Front matter (abstract EN + Swedish summary) last

## Cursor usage

```
@thesis/CONTEXT.md @thesis/draft/paper/04_results.md
Draft Results section ~1200 words, exploratory pilot tone.
```

## Export to Word (Pandoc)

1. Install [Pandoc](https://pandoc.org/).
2. Keep your styles in **`My Template.docx`** at the repo root (synced automatically).
3. Run from repo root: `.\thesis\build.ps1` → updates **`output/methods.docx`** only.
4. Full paper/thesis: `-Target paper` or `-Target thesis` (optional).

Full guide: **`PANDOC.md`**.

## Analysis outputs (do not edit)

Source data and figures live in `../analysis/output/`. Copy PNGs into `thesis/figures/` when inserting in Word.
