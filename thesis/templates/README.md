# KTH Word reference template for Pandoc

Pandoc can apply your faculty’s fonts, margins, and heading styles when you provide a **reference document**.

## Setup

1. Use your Word template (e.g. `My Template.docx` in the repo root).
2. **Save a copy** here as:
   ```
   thesis/templates/kth_reference.docx
   ```
   (Already copied from `My Template.docx` when you added it to the project.)
3. In that file, check that these Word styles exist and look correct:
   - **Title**, **Author** (optional; YAML metadata can fill these)
   - **Heading 1**, **Heading 2**, **Heading 3** (chapter / section / subsection)
   - **Body Text** or **Normal**
   - **Table**, **Caption** (if your template defines them)

4. Run:
   ```powershell
   .\thesis\build.ps1
   ```

If `kth_reference.docx` is missing, the build still works using Pandoc’s default Word styles.

## Tips

- Keep the reference doc **minimal** (styles only); delete sample body text if the template allows.
- Do **not** commit a template with personal supervisor comments unless you intend to—this file is optional in git.
- After the first good export, tweak styles in `kth_reference.docx` and rebuild; all future exports inherit those changes.
