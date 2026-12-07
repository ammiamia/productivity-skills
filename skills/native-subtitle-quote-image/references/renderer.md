# Renderer usage

Resolve `<SKILL_DIR>` from this skill's directory. Requires Python 3.10+, Pillow and FFmpeg (or imageio-ffmpeg). Dependencies are in `../requirements.txt`; install into a task virtual environment if missing under the host's permissions. Script mode needs a suitable font; use `--font` when auto-discovery fails. URL acquisition is separate and requires authorized media access, optionally yt-dlp; this renderer takes a local video.

```bash
python <SKILL_DIR>/scripts/check_environment.py --script-mode
python <SKILL_DIR>/scripts/native_subtitle_stitch.py sample video.mp4 --out candidates.jpg
python <SKILL_DIR>/scripts/native_subtitle_stitch.py band video.mp4 -t 1 --band-top 0.78 --band-bottom 0.96 --out band.jpg
```

Native manifest example (replace times with inspected stable frames):

```json
{"images": [{"title": "Example", "times": [1, 2, 3, 4, 5]}]}
```

```bash
python <SKILL_DIR>/scripts/native_subtitle_stitch.py render video.mp4 --manifest manifest.json --out-dir output --aspect 3:4 --width 1440 --band-top 0.78 --band-bottom 0.96
```

Script subtitle input:

```json
{"lines": [{"t": 1, "text": "Reviewed first line"}, {"t": 2, "text": "Reviewed second line"}]}
```

```bash
python <SKILL_DIR>/scripts/native_subtitle_stitch.py render-script video.mp4 --script script.json --out quote.jpg --aspect 3:4 --width 1440
```

Times must be strictly increasing and within the source duration. Do not overwrite approved outputs; use a new filename/directory. Use `--help` for mode-specific controls. Inspect each output, not only the exit code. The title is a filename label, not a rendered quote. Synthetic test clips verify mechanics only, never source authenticity or editorial quality.
