---
name: native-subtitle-quote-image
description: Create video quote collages from real frames, preserving burned-in subtitles or explicitly labeling reviewed drawn subtitles.
---

# Video subtitle collages

Use authorized local video or accessible online media. Check whether subtitles remain when player CC is disabled. Never silently switch modes.

- Native mode preserves original frame pixels: no OCR redraw, translation or rewriting.
- Script mode draws reviewed transcript/translation over real frames and must be labeled as added subtitles.

Read or produce a timecoded transcript to choose one coherent argument per image. Sample around candidate timestamps, avoiding transitions, duplicate sentences, empty subtitles and unstable frames. Store source, mode, ordered timestamps and reviewed text in a manifest. Extract real frames with available video tooling such as FFmpeg; do not fabricate frames with image generation.

Default canvas 1440×1920 (3:4), five increasing timestamps, one hero frame plus four tightly adjoining subtitle bands. Hero occupies about 70%; remaining bands about 7.5% each with no gaps. Fewer lines leave more room for the hero. For native single-line subtitles start by previewing the 78–96% vertical region, expanding for two-line or higher subtitles. Completeness takes priority over tight cropping.

Choose a hero with clear expression/action and intact subject. In script mode use readable CJK-capable fonts where needed, high contrast and short lines; verify names and numbers. Upscaling the canvas does not restore source detail.

Inspect each final image at full size and as a thumbnail: complete text, stable frame, correct order, intact face, no UI, correct mode label and no excess gaps. After three unsuccessful corrections, choose a better segment or report the limit.

Deliver individual images, manifest, contact sheet and checks actually performed. Preserve previous outputs. Missing permissions, inaccessible source or absent burned-in subtitles must be resolved rather than bypassed. A portable renderer is bundled; see [renderer usage](references/renderer.md) and [visual layout](references/visual-style.md).
