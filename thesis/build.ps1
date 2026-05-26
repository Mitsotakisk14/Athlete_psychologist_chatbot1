# Build Word (.docx) from thesis Markdown via Pandoc.
#
#   .\thesis\build.ps1              -> methods.docx (default)
#   .\thesis\build.ps1 -Target results
#   .\thesis\build.ps1 -Target both
#
# Requires: pandoc (https://pandoc.org/)

[CmdletBinding()]
param(
    [ValidateSet('methods', 'results', 'background', 'both', 'paper', 'thesis')]
    [string] $Target = 'methods'
)

$ErrorActionPreference = 'Stop'
$ThesisRoot = $PSScriptRoot
$RepoRoot = Split-Path $ThesisRoot -Parent
$OutDir = Join-Path $ThesisRoot 'output'
$TemplatesDir = Join-Path $ThesisRoot 'templates'
$RefDoc = Join-Path $TemplatesDir 'My Template.docx'
$LegacyRefDoc = Join-Path $TemplatesDir 'kth_reference.docx'
$LegacyUserTemplate = Join-Path $RepoRoot 'My Template.docx'
$BorderScript = Join-Path $ThesisRoot 'scripts\fix_docx_table_borders.py'

function Test-Pandoc {
    $cmd = Get-Command pandoc -ErrorAction SilentlyContinue
    if (-not $cmd) {
        Write-Error @"
Pandoc not found. Install from https://pandoc.org/ or run:
  winget install --id JohnMacFarlane.Pandoc
"@
    }
    & pandoc --version | Select-Object -First 1
}

function Sync-ReferenceTemplate {
    if (Test-Path -LiteralPath $RefDoc) {
        Write-Host "Using template: thesis/templates/My Template.docx"
        return
    }
    if (Test-Path -LiteralPath $LegacyUserTemplate) {
        New-Item -ItemType Directory -Force -Path $TemplatesDir | Out-Null
        Copy-Item -LiteralPath $LegacyUserTemplate -Destination $RefDoc -Force
        Write-Host "Imported template from repo root 'My Template.docx'."
        return
    }
    if (Test-Path -LiteralPath $LegacyRefDoc) {
        Copy-Item -LiteralPath $LegacyRefDoc -Destination $RefDoc -Force
        Write-Host "Imported template from legacy kth_reference.docx."
        return
    }
    Write-Host "No template at thesis/templates/My Template.docx - using Pandoc default Word styles."
}

function Get-PandocBaseArgs {
    $args = @(
        '--from=markdown+pipe_tables+tex_math_single_backslash'
        '--to=docx'
        '--standalone'
        '--number-sections'
        '--wrap=auto'
    )
    if (Test-Path -LiteralPath $RefDoc) {
        $args += "--reference-doc=$RefDoc"
        Write-Host "Using reference doc: $RefDoc"
    }
    return $args
}

function Add-TableBorders {
    param([string] $DocxPath)
    if (-not (Test-Path -LiteralPath $BorderScript)) {
        Write-Warning "Border script missing: $BorderScript"
        return
    }
    $py = Get-Command python -ErrorAction SilentlyContinue
    if (-not $py) {
        Write-Warning "Python not found; skipping table borders for $DocxPath"
        return
    }
    & python $BorderScript $DocxPath
    if ($LASTEXITCODE -ne 0) { throw "fix_docx_table_borders.py failed for $DocxPath" }
}

function Invoke-PandocBuild {
    param(
        [string] $Name,
        [string[]] $InputFiles,
        [string] $OutputFile,
        [switch] $TableOfContents
    )

    foreach ($f in $InputFiles) {
        if (-not (Test-Path -LiteralPath $f)) {
            throw "Missing input file: $f"
        }
    }

    New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
    $outPath = Join-Path $OutDir $OutputFile
    $pandocArgs = Get-PandocBaseArgs
    if ($TableOfContents) {
        $pandocArgs += '--toc'
        $pandocArgs += '--toc-depth=3'
    }

    $yaml = Join-Path $ThesisRoot 'metadata.yaml'
    if (Test-Path -LiteralPath $yaml) {
        $pandocArgs += $yaml
    }

    $allArgs = $pandocArgs + $InputFiles + @('-o', $outPath)
    Write-Host "`nBuilding $Name -> $outPath"
    Push-Location $RepoRoot
    try {
        & pandoc @allArgs
        if ($LASTEXITCODE -ne 0) { throw "pandoc exited with code $LASTEXITCODE" }
    } finally {
        Pop-Location
    }
    Add-TableBorders -DocxPath $outPath
    Write-Host "OK: $outPath"
    return $outPath
}

Test-Pandoc | Out-Host
Sync-ReferenceTemplate
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$methodsMd = Join-Path $ThesisRoot 'draft\paper\03_methods.md'
$resultsMd = Join-Path $ThesisRoot 'draft\paper\04_results.md'
$backgroundMd = Join-Path $ThesisRoot 'draft\paper\02_background.md'
$paperWhole = Join-Path $ThesisRoot 'draft\paper\Paper_Whole.md'
$paperParts = @(
    (Join-Path $ThesisRoot 'draft\paper\00_abstract.md')
    (Join-Path $ThesisRoot 'draft\paper\01_introduction.md')
    (Join-Path $ThesisRoot 'draft\paper\02_background.md')
    (Join-Path $ThesisRoot 'draft\paper\03_methods.md')
    (Join-Path $ThesisRoot 'draft\paper\04_results.md')
    (Join-Path $ThesisRoot 'draft\paper\05_discussion.md')
    (Join-Path $ThesisRoot 'draft\paper\06_conclusion.md')
    (Join-Path $ThesisRoot 'draft\paper\07_appendix.md')
)
$thesisFiles = @(
    (Join-Path $ThesisRoot 'draft\00_front_matter.md')
    (Join-Path $ThesisRoot 'draft\01_introduction.md')
    (Join-Path $ThesisRoot 'draft\02_background.md')
    (Join-Path $ThesisRoot 'draft\03_methodology.md')
    (Join-Path $ThesisRoot 'draft\04_summary_of_article.md')
    (Join-Path $ThesisRoot 'draft\05_learning_outcomes.md')
    $paperWhole
    (Join-Path $ThesisRoot 'REFERENCES.md')
)

$built = @()

function Build-Methods {
    Invoke-PandocBuild -Name 'Methods (03_methods.md)' -InputFiles @($methodsMd) -OutputFile 'methods.docx'
}

function Build-Results {
    Invoke-PandocBuild -Name 'Results (04_results.md)' -InputFiles @($resultsMd) -OutputFile 'results.docx'
}

function Build-Background {
    Invoke-PandocBuild -Name 'Background (02_background.md)' -InputFiles @($backgroundMd) -OutputFile 'background.docx'
}

switch ($Target) {
    'methods'    { $built += Build-Methods }
    'results'    { $built += Build-Results }
    'background' { $built += Build-Background }
    'both'       { $built += Build-Methods; $built += Build-Results }
    'paper' {
        if (Test-Path -LiteralPath $paperWhole) {
            $built += Invoke-PandocBuild -Name 'paper (Paper_Whole.md)' -InputFiles @($paperWhole) -OutputFile 'paper.docx'
        } else {
            $built += Invoke-PandocBuild -Name 'paper (sections)' -InputFiles $paperParts -OutputFile 'paper.docx'
        }
    }
    'thesis' {
        $built += Invoke-PandocBuild -Name 'full thesis' -InputFiles $thesisFiles -OutputFile 'thesis_full.docx' -TableOfContents
    }
}

Write-Host "`nDone."
$built | ForEach-Object { Write-Host "  $_" }
