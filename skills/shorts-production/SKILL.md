---
name: shorts-production
description: Produce a YouTube Short from verified product picks — verify picks in ad libraries, write a listicle script, download ad demo clips, generate on-camera presenter segments, assemble locally with ffmpeg, iterate to an approved cut, and ship a publish pack.
---

# Shorts Production

A 7-step workflow for producing a Shorts video the way a working channel
does it: picks verified against real ad data first, presenter segments
generated from an approved persona, everything assembled locally, iterated
until the cut is approved, then shipped with cover, title and description.

## Configuration (fill in before first use)

| Placeholder | What it is | Example |
|---|---|---|
| `CHANNEL` | The channel (handle, display name) | `@ammiamia` — "Mia Taylor \| Ad Creative & Meta Ads" |
| `PERSONA_IMAGE` | Approved presenter reference image | Everyday near-no-makeup selfie, realistic skin, messy hair, study background (see Persona below) |
| `BRAND_COLOR` | Brand accent colour | Denote green `#1DBF73` |
| `NICHE` | What the channel analyses | Meta ads / DTC / e-commerce product research |
| `WORKBENCH_VIDEO_LINE` | Where scripts are synced as records | Social content workbench, video line |
| `TOOLS` | Local tooling | Python 3.12, ffmpeg / ffprobe, MyAdLibrary, Muse video generation |

## Stance and lead format (decide once, don't re-litigate per video)

- **Analyst IP, not a merchant.** The channel is not a seller: no pure
  single-product demo format (problem → "Vs…" → solution is a seller's
  format), no free promotion of other people's products, no shopping links
  or CTAs. Products and ads appear only as **case evidence** for a marketing
  insight aimed at sellers / marketers, with data and the presenter's verdict
  as the content.
- **Lead format: the winning-product listicle.** Picks ranked by data (ad
  volume / days running), each with one number and a one-line verdict, no
  shopping links. Picks must be **physical e-commerce / Shopify products,
  not apps**.
- **Reference structure (from verified high-play references):**
  identity-carrying hook, presenter on screen only about 20–40% of the
  runtime, and an abrupt ending with **no CTA** so the video loops. Proven
  hits cluster in 2023–24; comparable recent videos mostly underperformed —
  the picks and the numbers are the variable that matters, not the format.

## Step 1 — Verify picks

Verify every pick in the Meta Ad Library plus the brand's own store. A
"winning" pick means ad longevity + creative multiplication + recent launch
density (Ad Library shows no sales or spend — never claim it does). Drop weak
picks; never force one. If your own product has no data for a pick category,
say so and use other sources — **do not credit that data to your product**.

## Step 2 — Write the script

Listicle structure, synced to the workbench video line as a draft record:

- 0–3s: **fullscreen presenter hook** ("i check ad libraries every day.
  these 3 products are quietly scaling right now");
- then fullscreen product verification footage with data as big text + a
  verdict line per pick;
- presenter outro, no CTA.

One hard number per pick, each number traceable to Step 1.

## Step 3 — Download demo footage

Use **MyAdLibrary's Facebook Ad Downloader**: paste the ad's `?id=` link,
about 2 minutes, no login. This is the proven route. Do not retry the failed
routes: manual extraction from the Ad Library page, the plugin's Download
button (the Ad Library bot-check wall blocks it), cloud-browser video
extraction. Verify downloads with ffprobe (expect 720×1280 vertical).

## Step 4 — Generate presenter segments

- **Generate with your own video generation from the approved persona image
  — not with a third-party UGC tool.** (Precedent: the UGCMaker route was
  reversed mid-production; the approved path is first-party generation.)
- **Persona:** everyday near-no-makeup selfie look with realistic skin
  (pores, forehead shine, a small chin pimple), messy hair, completely
  freckle-free, study background (bookshelf, desk, lamp, warm light). The
  face may differ from the reference image but must **not look older**, and
  must not look like an influencer.
- **~5 short segments per listicle** (hook + one beat per pick + outro).
- **Use each generated clip's own audio** for lip-sync — external dubbing
  mismatches. If pacing needs it, speed up video + audio together by ~5%
  (`atempo 1.05`), never more.

## Step 5 — Assemble locally (ffmpeg)

- Presenter about one quarter of the runtime; demos lengthened, data text
  from the start of each demo.
- One unified warm colour grade across all presenter segments.
- Captions re-timed from silence detection on the final audio.
- Data overlays (big text) + fixed end card. **End-card rule: only credit
  the source that actually provided the numbers.** If the numbers came from
  the Meta Ad Library, the end card must not say "data from [your product]".
- Deliver two files: a **compressed preview** (`crf 28` + `faststart`,
  ~5 MB) for chat viewing, and the **full-quality file** for upload.

## Step 6 — Iterate (v1 → approved)

Known iteration axes, in the order they were hit in practice: rhythm
(presenter share too high) → stray laughter in generated audio → fake-looking
freckles → speech pace → lip-sync → colour consistency across clips. Fix one
axis per version, re-check the previous ones, and get an explicit approval
("可以") before calling a cut final. Flag residual risks to the user instead
of silently re-rendering (e.g. "listen once for filler laughter in pauses").

## Step 7 — Publish pack

Ship together, in one message:

- **Cover** (1080×1920): hook frame of the presenter + big text, brand
  colour accent.
- **Title options:** recommended title + 2 alternates. No emoji, no "Top"
  unless the format demands it.
- **Paste-ready description:** hook line + the picks with numbers and dates
  + an evidence line ("Evidence: Meta Ad Library, checked [date]. Ad volume
  is not sales…") + "No shopping links — these are case studies, not
  recommendations to buy." + feature link with UTM + hashtags.
- **Upload checklist:** upload the full-quality file (not the preview); tick
  YouTube's AI-generated-content disclosure; listen once for stray laughter
  in pauses.
- After the user publishes, backfill the published URL into the workbench
  video-line record and mark it 已发布.

## Report

When a cut is delivered, give the user: the preview + full-quality file, the
cover, title + description, the checklist, the end-card source caveat, and
one line naming the known residual risk. Never claim numbers were re-verified
on a later date than they were — the description itself carries the check
date, so it can be published as-is.
