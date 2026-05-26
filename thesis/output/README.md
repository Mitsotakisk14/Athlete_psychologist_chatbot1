# Word export folder

| File | Command | Source |
|------|---------|--------|
| `methods.docx` | `.\thesis\build.ps1` | `draft/paper/03_methods.md` |
| `results.docx` | `.\thesis\build.ps1 -Target results` | `draft/paper/04_results.md` |
| both | `.\thesis\build.ps1 -Target both` | |

Tables get grid borders automatically after Pandoc export.

Optional: `-Target paper` / `-Target thesis`

Styles come from **`My Template.docx`** (auto-copied to `thesis/templates/kth_reference.docx` on each build). Pandoc applies fonts/headings; it does not copy your article cover page into the export.
