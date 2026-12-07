# Local rendering

Requires Python 3.10+, FFmpeg and ffprobe on PATH (FFmpeg with libx264, AAC and libass). No API or paid generation required. Paths below are relative to the manifest, not the skill directory. Resolve script paths from SKILL.md.

```json
{
  "output": "output/final.mp4",
  "captions": "captions.ass",
  "shots": [
    {"video": "presenter.mp4", "audio": "presenter.mp4", "video_start": 0, "audio_start": 0, "duration": 2, "speed": 1},
    {"video": "demo.mp4", "duration": 2}
  ]
}
```

`captions` is optional. A shot without `audio` intentionally renders silence; explicitly pass the same file for native presenter audio. Duration is OUTPUT seconds; input consumption is duration × speed. Output is fixed at 720×1280, 30fps with center crop; it can crop important content and does not restore source detail. Supported speed is 0.5–2; choose by actual intelligibility, not the permitted maximum.

```bash
python <SKILL_DIR>/scripts/render.py manifest.json --dry-run
python <SKILL_DIR>/scripts/render.py manifest.json
python <SKILL_DIR>/scripts/normalize_ass.py captions.ass --check
python <SKILL_DIR>/scripts/normalize_ass.py captions.ass corrected.ass
```

The renderer refuses an existing MP4, checks source lengths and Cap-style subtitle overlaps, writes a timeline JSON, and checks full decoding. Use a fresh output name for retries. `normalize_ass.py` truncates overlapping events only in style `Cap`; other styles/layers stay unchanged. It does not verify transcript meaning, typography or overlaps in other styles. Inspect boundary frames and listen to the final cut. Keep source media, identity references and outputs outside this repository.
