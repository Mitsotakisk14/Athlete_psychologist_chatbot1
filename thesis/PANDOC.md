# Pandoc → Word workflow

Convert Markdown drafts to editable **.docx** (equations as Word math, tables as Word tables).  
Tool: [Pandoc](https://pandoc.org/).

## One-time setup

1. **Install Pandoc** (Windows):
   ```powershell
   winget install --id JohnMacFarlane.Pandoc
   ```
   Or download the `.msi` from [pandoc.org](https://pandoc.org/).

2. **KTH reference template (optional but recommended)**  
   - Open your official KTH Word template.  
   - Save a copy as: `thesis/templates/kth_reference.docx`  
   - Pandoc applies its heading/body styles to the output.  
   - See `thesis/templates/README.md`.

3. **Verify**:
   ```powershell
   pandoc --version
   ```

## Build commands

From the repo root:

```powershell
.\thesis\build.ps1
```

| Command | Output |
|---------|--------|
| `.\thesis\build.ps1` | **`thesis/output/methods.docx`** (default — Methods only) |
| `.\thesis\build.ps1 -Target paper` | Optional: full appended article |
| `.\thesis\build.ps1 -Target thesis` | Optional: wrapper + paper + references |

**One Word template:** `My Template.docx` at the repo root. Each build copies it to `thesis/templates/kth_reference.docx` for Pandoc styles (fonts, Heading 1–3). You do not maintain two templates by hand.

Open **`thesis/output/methods.docx`** after editing `draft/paper/03_methods.md`.

## What gets converted

**Paper** (`paper.docx`): `draft/paper/Paper_Whole.md` (fallback: section files `00_abstract.md` … `07_appendix.md`).

**Full thesis** (`thesis_full.docx`):

1. `draft/00_front_matter.md`
2. `draft/01_introduction.md` … `05_learning_outcomes.md`
3. `draft/paper/Paper_Whole.md`
4. `REFERENCES.md`

Metadata (title, author) comes from `thesis/metadata.yaml`.

## Writing rules (so conversion works)

### Equations

Use LaTeX in Markdown:

- Inline: `\( \rho_d \)`, `\( s' = 6 - s \)`
- Display (own line):
  ```markdown
  \[
  \text{BFI}_d = \frac{1}{6}\sum_{i \in I_d} s_i'
  \]
  ```

Pandoc turns these into **editable Word equations** (OMML).

### Tables

Use pipe tables (already in Methods/Results):

```markdown
| Domain | Items |
|--------|-------|
| Extraversion | 1R, 6, 11, ... |
```

Put captions as a line above: `**Table 5.** BFI-2-S item sets.`

### Figures

Placeholders like `*[Insert Figure 1 here in Word.]*` stay as text. Either:

- Insert PNGs manually in Word after build, or  
- Switch to image syntax (paths relative to repo root):
  ```markdown
  ![Participant flow.](thesis/figures/fig1_flow.png){ width=80% }
  ```

Figure list: `thesis/figures/FIGURE_LIST.md`. Plots: `analysis/output/` (copy PNGs into `thesis/figures/` if you use image syntax).

### References

Citations `[1]`–`[15]` stay as typed text; format the bibliography in Word/Zotero after export. Automatic citeproc can be added later via `REFERENCES.bib` if needed.

## After export (Word pass)

1. Update TOC: right-click table of contents → **Update Field**.  
2. Apply KTH cover/title page from the official template if not in `kth_reference.docx`.  
3. Insert figures (Methods Figs 1–3, Results Figs 4–7).  
4. Renumber tables/figures to match KTH if the template differs.  
5. Swedish abstract and final reference formatting.

## Manual Pandoc (without script)

Paper only:

```powershell
cd c:\Thesis\Athlete_psychologist_chatbot
pandoc thesis/draft/paper/Paper_Whole.md `
  -o thesis/output/paper.docx `
  --from=markdown+tex_math_single_backslash `
  --standalone --number-sections `
  --reference-doc=thesis/templates/kth_reference.docx
```

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `pandoc` not recognized | Install Pandoc; restart terminal |
| Equation shows as raw LaTeX | Use `\(...\)` or `\[...\]`; enable `tex_math_single_backslash` |
| Wrong heading styles | Add `thesis/templates/kth_reference.docx` |
| Table too wide | Resize columns in Word |
| `Paper_Whole.md` out of date | Regenerate from sections (see below) or edit sections and rebuild |

### Regenerate `Paper_Whole.md` from sections

```powershell
python -c "
from pathlib import Path
root = Path('thesis/draft/paper')
order = ['00_abstract.md','01_introduction.md','02_background.md','03_methods.md',
         '04_results.md','05_discussion.md','06_conclusion.md','07_appendix.md']
parts = ['# Chat-Based Communication Profiling for Football Coaching Support\n',
         '## Appended paper — full text\n',
         '**Author:** Dimitrios Katsoridas · **References:** [1]–[15] in thesis/REFERENCES.md\n','---\n\n']
for f in order:
    text = (root/f).read_text(encoding='utf-8')
    lines, out, skip = text.splitlines(), [], True
    for line in lines:
        if skip and line.strip().startswith('<!--'): continue
        if skip and line.strip() == '': continue
        skip = False
        if line.strip().startswith('<!--'): continue
        out.append(line)
    parts.append('\n'.join(out).strip()+'\n\n---\n\n')
parts.append('## References\n\nSee thesis/REFERENCES.md [1]–[15].\n')
(root/'Paper_Whole.md').write_text(''.join(parts), encoding='utf-8')
print('Wrote Paper_Whole.md')
"
```

Then run `.\thesis\build.ps1` again.

## Workflow summary

```
Cursor (edit .md) → build.ps1 → thesis/output/*.docx → Word (KTH polish, figures)
```

Do not hand-build tables/equations in Word if they already live in Markdown—edit source and re-run the build.
