#!/usr/bin/env python3
"""Optimize genuine WysiQ app screenshots (never synthesize product UI)."""
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parent.parent/'assets'
for inp,out,maxw in [
 ('graph_multiseries.png','world-hero.webp',1600),
 ('graph_line_overlay.png','world-overlay.webp',1600),
 ('graph_polar.png','world-polar.webp',1600),
 ('www_catalog.png','world-catalog.webp',1250)]:
    if not (root/inp).is_file():

        print("Skipped",inp,"(original PNG in external archive)")

        continue

    with Image.open(root/inp) as im:
        im=im.convert('RGB')
        if im.width>maxw: im.resize((maxw,round(maxw*im.height/im.width)),Image.Resampling.LANCZOS).save(root/out,'WEBP',quality=85,method=6)
        else: im.save(root/out,'WEBP',quality=85,method=6)
        print(inp,'->',out,(root/out).stat().st_size)
