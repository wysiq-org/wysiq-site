# WysiQ World - Lightweight website, 27 November 2026

This package is a complete website, not an incremental patch.

## Why it is smaller

- No video files were included in the former 63 MB package.
- Two pairs of duplicate, old HTML white papers were removed.
- The two remaining HTML white papers now reuse common graphical assets
  instead of embedding multiple copies of 3 huge base64 PNG screenshots.
- Raw graph screenshots are replaced by pixel-exact lossless WebP images.
- Editable DOCX and ODT files and duplicate legacy logos/screenshots are
  preserved in the separate archives ZIP.
- The online PDF white papers and the full illustrated HTML Signals guides
  remain available. Links to offsite ODT/DOCX files have been replaced by
  explanatory notes in the five main site languages.
- Page content, JSON connectors, releases, starter packs and GitHub Pages
  structure were retained.

## Publish to an existing GitHub Desktop clone

1. BACK UP the existing clone.
2. Extract this archive. Copy the **contents** of wysiq-site/ into the
   existing repository directory, overwriting matching files, keeping .git.
3. In PowerShell, from the repository root, run:
   powershell -ExecutionPolicy Bypass -File .\site-tools\cleanup_legacy_assets.ps1
4. Verify the Changes tab in GitHub Desktop includes file deletions.
5. Commit and Push. Old files otherwise stay in Git despite this smaller ZIP.

## Separate archive

WysiQ_Archives_Documents_et_Images_20261127.zip contains all files removed
from the public site package, with original paths, plus a manifest.
It is for safekeeping/off-site document distribution, not for copying
back into the website. Publishing it to the root website would undo the
size reduction. Store independently or attach to a GitHub Release.

## Notes

The main release ZIP includes a cleanup tool for existing Git clones.
No existing site download links to missing files should remain after
applying the new package. Test the public site after publishing.
