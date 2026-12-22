---
name: video-playback-testing
description: Decode frames, check timing and measure audio. Use only for verification of this output type.
---
# Media playback
Use universal-quality-control once. Run python3 scripts/check.py case.json relative to this skill. File references must stay under the case directory. Keep evidence private, report only results and relevant gaps. A failed or blocked check cannot certify a release. Use the actual target build.

Example: {"video":"preview.mp4","seconds":[9.8,10.2],"mean_dbfs":[-35,-10],"max_dbfs":[-20,0],"min_unique":3,"max_dark":1}
Choose ranges for the approved mix and runtime. Set audio false only for intentionally silent deliverables. Decode with FFmpeg, inspect 2 grayscale thumbnails per second for repeated or dark samples, and measure mean and peak dBFS. Sampling can miss short defects. Still images and dark scenes can be intentional. No LUFS or true-peak claim. Play the actual export on its target player and check dialogue, edits, captions and sync at start, middle and end. Record any unavailable playback checks.
