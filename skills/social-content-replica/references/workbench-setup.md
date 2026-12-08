# Set up your own social content workbench

This is the build spec for the workbench the `social-content-replica` skill
operates. Any AI that can build a small database-backed web app can build it
from this file — no specific stack is required. The skill itself
(`SKILL.md`) is the operating manual once the workbench exists; this file is
how to get one.

## What it is

One workbench, organised by skill line (not by product — a product is only a
filter / tag). Four modules:

- **Records （工作记录）** — one per social post: draft, published, or
  harvested. Each links back to the inspiration or case it came from.
- **Inspirations （灵感库）** — imitable content and benchmark accounts,
  saved for later replication.
- **Cases （案例库）** — counter-intuitive money-makers collected as raw
  material for case posts.
- **Products** — the products being marketed. Each record, inspiration and
  case belongs to one product.

## Data model

### products
`id, name, website, summary, audience, markets, color_index, archived`

### inspirations
`id, title, source_url, platform` (X / Threads / Instagram / TikTok /
小红书 / YouTube / …)`, format` (video / image_text / post / other),
`category` (benchmark / social / video)`, body` (condensed core text —
keep it short)`, breakdown` (hook / structure / CTA / what is replicable),
`tags, product_id, state` (pending 待复刻 / used 已复刻)`, cover_url`

Categories:
- `benchmark` （对标账号） — a benchmark account's home page, saved to
  study its format. Its replica button reads "replicate from this account".
- `social` （社媒灵感） — a social post worth replicating.
- `video` （视频灵感） — a video post. Three save paths: a quick-save bar
  (paste a link only, platform auto-detected from the domain, title may be
  left empty and edited later); a full form with video-oriented hints
  (hook, first 3 seconds, shot structure, pacing); or dropping a video link
  in chat and saving it from there. Cards carry a "video" badge and a direct
  "watch video" link; the replica button generates a video storyboard-script
  draft.

### cases
`id, product_name, concept` (one-line concept)`, counter_point` (the
counter-intuitive point)`, key_metric` (key number — third-party estimate,
with its source)`, metric_source, library_metric` (your own data panel /
library measurement — kept strictly separate from the third-party
estimate)`, source_url` (discovery source, metadata only — never appears in
post copy)`, category` (product 反常识产品 / shop Shopify 店铺 / ad Ad 广告）`,
product_id, state` (pending / posted)`, notes`

A case qualifies when the concept sounds absurd or trivial while its
ad / download numbers are disproportionately large. Obvious big spenders
do not qualify.

### records
`id, title, body, channel` (X / Threads / Facebook / 小红书 / 长文 …)`,
language, line` (social / video)`, product_id, target_url` (feature link),
`status` (draft 草稿 / published 已发布 / harvested 已回收数据）`,
published_url, inspiration_id` (nullable)`, case_id` (nullable)`, notes`

Statuses are exactly these three. Switching a record to published must ask
for the published post's link to backfill it (backfilling later is allowed;
a published card without a URL shows a "backfill link" prompt).

## Actions

- Products: `addProduct / updateProduct / setProductArchived / listProducts`
- Records: `addRecord / updateRecord / deleteRecord / listRecords / getBoard`
- Inspirations: `addInspiration / updateInspiration / deleteInspiration /
  listInspirations`
- Cases: `addCase / updateCase / deleteCase / listCases`
- Generation (the core — rules in `SKILL.md`):
  - `createReplicaDraft(inspiration_id, feature_url)` — replicate a draft
    from an inspiration
  - `createCaseDraft(case_id, feature_url)` — generate a case post from a
    case
  - `transformRecord(record_id, mode)` — rewrite, mode in shorten （变短） /
    fit_x （压到 X 免费额度，约 230 加权字符） / casual （更口语） / expand
    （扩写）
  - `adaptRecord(record_id, platforms[])` — one-click multi-platform
    adaptation: one NEW draft record per selected platform (X / Threads /
    Facebook / 小红书图文版 / 长文版）, original untouched, statuses
    independent

## UI behaviours that make the workflow work

- Each record card shows a character count and the four rewrite buttons.
- Each draft card shows two short source links: the inspiration entry and
  the original post. Case drafts show the case entry and its source.
- A draft generated from a video inspiration is three clearly separated
  blocks — post copy / the video spec / numbers to fill in before
  publishing — never storyboard, body and placeholders mixed into one
  block.
- For a prompt-column account (e.g. a daily image-prompt series), drafts
  follow that column's fixed format: main post (three lines) + follow-up
  post with the full prompt. Record cards display the two parts as two
  blocks with separate copy buttons; rewriting never edits the follow-up
  prompt.
- Switching a record to published expands an inline box to paste the
  published URL.
- Inspiration and case lists have top tabs with counts per category.

## Quick start

1. Create the four tables above, empty. Add one product (name, website,
   audience). No seed data — the library fills up from what you save.
2. Fill in the configuration in `SKILL.md` (feature link, UTM parameter,
   benchmark accounts, character limit, data source).
3. Set the tone exemplar: one post you published yourself that sets the
   standard for generated copy. If you have none yet, pick one benchmark
   post and write down in one line what makes its tone work — hook first,
   one number, no marketing speak — and replace it with your own post as
   soon as you publish one.
4. Save three benchmark accounts and five imitable posts. Generate your
   first replica draft from one of them, check the character count and the
   number against your own data panel, and publish it. The workbench earns
   its keep from the second week on, when the library is big enough to
   browse instead of search.
