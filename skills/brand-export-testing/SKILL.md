---
name: brand-export-testing
description: Check approved colors, visual changes and export specs. Use only for verification of this output type.
---
# Brand export
Use universal-quality-control once. Run python3 scripts/check.py case.json relative to this skill. File references must stay under the case directory. Keep evidence private, report only results and relevant gaps. A failed or blocked check cannot certify a release. Use the actual target build.

Example: {"image":"final.png","format":"PNG","size":[1200,630],"mode":"RGB","swatches":[[20,20,"#334455",3]],"baseline":"approved.png","pixel_tolerance":2,"max_changed":0.001}
Use approved coordinates, sample RGBA tolerance and baseline. Baseline and swatches are optional when checking only dimensions and format. max_changed is a fraction of pixels. Never approve the new file as its own reference. Inspect the final export for cropping, logo placement, typography, claims and rights. For PDF or vector work check the actual export separately and compare consistent raster previews.
