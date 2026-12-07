---
name: threads-daily-prompt
description: Daily topic picks for a Threads column that shares AI image prompts — find 3 trending, reproducible photo-restyle plays from real social posts each morning, save them as inspirations only (never write the post), and report one line per pick.
---

# Threads Daily Prompt Picks

A scheduled task that finds the next day's topics for a Threads column sharing
AI image prompts. It only finds inspirations — the user writes the posts
themselves. The worked example below is a Traditional Chinese column,
「一天解鎖一個prompt」 (one prompt a day), for the account `@ammiamia_`;
adapt the account, language and format to your own column.

## Configuration (fill in before first use)

| Placeholder | What it is | Example |
|---|---|---|
| `ACCOUNT_HANDLE` | The Threads account | `@ammiamia_` |
| `COLUMN_FORMAT` | The column's fixed post format | Main post: 「一天解鎖一個prompt：」 + one line praising the style + 「Prompt 如下 ⤵️」, with the result image. Follow-up post: 「快來試試：」 + the full prompt text. |
| `INSPIRATION_STORE` | Where inspirations are saved | A social content workbench (space slug `she-mei-nei-rong-gong-zuo-tai`), `addinspiration` action, `product_id` for this account |
| `AUDIENCE` | Who reads the column | Chinese-speaking AI art / design lovers and creators |
| `POSTED_STYLES` | Styles already posted (avoid repeating) | Headshots, dolls, retro magazine collage, frame design, hand-drawn homepage, black-blue line collage, high-end posters, four-mood styles, GTA6 posters, split posters |
| `PREFERRED_REGIONS` | Optional audience-market preference | Set from the user’s target audience; no default exclusion |
| `AVOID_REGIONS` | Optional explicit editorial scope | Empty unless supplied by the user |

## Execution scope

Schedules below are examples, not installed automations. Run once unless recurring execution is requested; confirm timezone and successful scheduler creation. Configure destinations and action scope first. Without authorization to send or save, deliver drafts/proposed records instead. Verify writes before reporting success.

## Schedule

- **When:** daily, morning (example: 10:23 local time).
- **Kind:** recurring agent task (`daily`, `time: 10:23`, `timing: window`).
- **Delivery:** one short report to the main chat after each run.

## Quota (set by the user)

Deliver **exactly 3 picks every day**. To fill the quota you may relax the
time window and the heat threshold (see Step 1), but **never** relax the
source rule, the region preference, the recognisability rule or the dedupe
rule. If you genuinely cannot fill 3, report the shortfall honestly — never
pad with unqualified picks.

## Source rule (most important)

Inspirations must come from **real posts on social platforms** — X, Threads,
Instagram, Xiaohongshu, TikTok — with a post link, publish time and visible
engagement (likes / saves / comments / plays) on the post itself. Blogs,
tutorial sites and aggregator guides are discovery leads only: follow the lead
to the platform post and verify it before it can be picked. If the original
post cannot be found, or its numbers don't support "trending", drop it. Heat
evidence must come from the platform post, never from a blog's retelling.

## Recognisability rule

Don't pick posts that are too recognisable: signature viral posts by
well-known creators in the same language circle make the account look like it
is copying. Prefer a distinct, adaptable visual mechanism rather than reproducing a signature composition; unfamiliar geography does not itself make copying original.
Precedent: a cinematic colour-grading post by a well-known creator in the same
Chinese-language circle was rejected for this reason.

## Dedupe rule

Before saving, check the inspiration store for this account: same source URL,
or the same play by the same author, must not be saved twice. A play already
stored under a different post also doesn't get saved again.

## Region preference

Use configured audience-market preferences only. Do not infer a creator’s location from their name or appearance. An unknown region is unknown, not a disqualification unless verified geography is essential to the request.

## Step 1: Find trends

Search X, Threads, Instagram, Xiaohongshu and TikTok for AI photo-prompt /
photo-restyle plays trending in the last 48 hours (search in both English and
Chinese: "viral AI photo prompt", "AI portrait style trend", "照片转绘
prompt", "AI 生图 爆款 prompt", "prompt 分享", "轉繪", …). To fill the quota
you may widen the window to 14 days and lower the heat bar to a few hundred
likes with healthy engagement — every pick must still trace to a specific,
verified original post. Gather 5–8 candidates.

## Step 2: Filter

A candidate must satisfy all of these:

- verifiable platform original post, with solid engagement numbers and
  publish time;
- source region matches the preference above;
- passes the recognisability rule;
- not a duplicate of anything already in the store;
- playable from one ordinary phone photo — low barrier;
- strong first image, fit to lead a post;
- prompt fully reproducible (a publicly posted full prompt is best; if not,
  the play must be clear enough to reconstruct);
- style not posted by the account in the last ~30 days (`POSTED_STYLES`).

Prefer people / emotion / identity restyles first, then seasonal and
hot-topic plays. End with 3 picks.

## Step 3: Save as inspirations (do not write posts)

Save each pick with the store's add-inspiration action:

- `category`: social, `platform`: the source platform, `product_id`: this
  account's id, `format`: `image_text` or `video` by the trend's form;
- `title`: the trend / style name;
- `source_url`: the platform post link (never a blog / guide link);
- `body` (kept short): the play in one line + the post's heat data (author,
  platform, publish time, likes / saves / comments / plays) + the full prompt
  text as publicly posted (needed for the follow-up post — record it as
  completely as possible; if it can't be had, note where it lives in the
  original's image cards / video);
- `breakdown`: why it fits this account (audience, history) + generation
  notes (follow the fixed `COLUMN_FORMAT`: the praise line for the main post,
  where the follow-up prompt comes from, image suggestions);
- `tags`: daily-pick + today's date + style keywords.

Do not create draft posts and do not write post copy — generation is the
user's job in the workbench. If an original prompt is paywalled or DM-gated,
label any reconstruction plainly as a reconstruction, never as the original.

## Step 4: Report

Send one short message to the main chat: today's list, one line per pick
(style name + one line of heat + source platform), and confirm the picks are
saved in the inspiration library.
