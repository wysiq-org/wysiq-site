# Run ONLY after copying the lightweight site contents into your existing clone.
# The list contains only files moved out of the active website in this release.
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$verify = @("papers/WysiQ_Livre_Blanc_FR_Octobre_2026.pdf",
            "papers/WysiQ_White_Paper_EN_October_2026.pdf",
            "assets/graph_line_overlay.webp",
            "assets/graph_polar.webp",
            "papers-fr.html")
foreach ($p in $verify) {
    if (-not (Test-Path (Join-Path $root $p))) { throw "Missing required file: $p. Copy the lightweight site first." }
}
$list = Join-Path $PSScriptRoot "obsolete_heavy_files.txt"
$count = 0
foreach ($p in (Get-Content -LiteralPath $list)) {
    $p = $p.Trim()
    if (-not $p) { continue }
    if ($p -notmatch '^(papers|assets|docs|guides)/' -or $p -match '\.\.') {
       throw "Unexpected path, cleanup cancelled: $p"
    }
    $full = Join-Path $root ($p.Replace('/', [IO.Path]::DirectorySeparatorChar))
    if (Test-Path -LiteralPath $full -PathType Leaf) {
        Remove-Item -LiteralPath $full -Force
        $count += 1
    }
}
Write-Host "Removed $count obsolete files. .git was not touched. Commit and Push the deletions in GitHub Desktop."
