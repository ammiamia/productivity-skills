---
name: social-content-replica
description: Social marketing replication — save imitable social content as inspirations, replicate it in a benchmark account's tone for your product, keep drafts short and readable, and syndicate one draft across X, Threads, Facebook and Xiaohongshu without touching the original. Includes the spec to build the workbench itself from scratch.
---

# Social Content Replica

A workbench workflow for marketing a product through social posts modelled on
benchmark accounts: you drop imitable content, it gets saved as an
inspiration, and a replica draft is generated in the benchmark tone — with
real numbers from your own data, never invented ones.

## Configuration (fill in before first use)

| Placeholder | What it is | Example |
|---|---|---|
| `WORKBENCH` | The content workbench (inspiration library + case library + draft records) | Social content workbench (`she-mei-nei-rong-gong-zuo-tai`) |
| `PRODUCT_NAME` / `PRODUCT_URL` | The product being marketed | Denote / `https://denote.net/` |
| `FEATURE_LINK` | The feature link used in posts | `https://denote.net/workspace/brand-library` |
| `UTM_PARAM` | Tracking parameter on every promo link | `?utm_source=ammia` (spelled exactly) |
| `BENCHMARK_ACCOUNTS` | Accounts whose tone and structure you copy | Hamza Blackwell `@HmzBlackwell`, Peekly `@peekly_app`, Henry Crochemore `@HenryCrochemore`, GetHookd `@gethookdai`, Can Ceylan `@canceylandigi` |
| `TONE_EXEMPLAR` | Your own published post that sets the tone standard | The Pushscroll post (see Tone below) |
| `X_CHAR_LIMIT` | Free X account limit | 280 chars; target ~230 weighted chars or fewer (URL counts 23, emoji / CJK count 2) |
| `DATA_SOURCE` | Where post numbers must come from | Your own data panel / Brand Library |

## Set up your own workbench

If you don't have a workbench yet, build one first — the full spec is in
`references/workbench-setup.md`: four modules (records, inspirations, cases,
products), the data model, the action interface, and the UI behaviours that
make the workflow work. Any AI that can build a small database-backed web app
can build it from that file, in any stack. Start empty: add your own product,
your benchmark accounts, and your own tone exemplar (a post you published
that sets the standard). The rest of this skill is the operating manual once
the workbench exists.

## Inspiration library

Save anything imitable — a link, a screenshot, a video. Three big categories:

- `benchmark` （对标账号） — a benchmark account's home page, saved to study its format;
- `social` （社媒灵感） — social posts worth replicating;
- `video` （视频灵感） — video posts (quick-save: paste a link only, platform
  auto-detected from the domain; full form for hooks, first 3 seconds, shot
  structure, pacing; or drop the link in chat and save it from there).

Each inspiration keeps: link, platform, format, cover, summary, hook /
structure / CTA, tags, and status 待复刻 / 已复刻. Keep saved
summaries condensed to core text + structure — long summaries don't get read.

## Tone (BENCH_TONE — applies to every generated draft)

Model the benchmark accounts, not marketing copy:

- all-lowercase English, one line per sentence, hook first;
- one concrete number per post;
- screenshots / video carry the story; the link sits alone on the last line;
- no hype adjectives, no "game-changer / unlock / supercharge", no salesy CTA.

**Exemplar #1 (the standard):** the user's own published Pushscroll post —
blunt lowercase hook ("the dumbest ideas make the most money"), one-sentence
function line, one number line, sign-off `data from Denote 👉 link`. Numbers
must come from your own data panel so the copy matches the attached
screenshot / video (that post used the panel's `$10,300/mo (est.)`, not the
third-party $100K claim). Estimates are marked `(est.)`.

**Never copy a benchmark line verbatim.** Borrow structure and tone only —
a copied hook line reads as copied.

## Replica drafts

1. Pick an inspiration (or a case from the case library) and generate a
   draft. A draft card shows a character count, rewrite buttons (shorten,
   compress to X 230 chars, more colloquial, expand), and two short links:
   the inspiration entry and the original post.
2. **Keep drafts clean and readable.** Match the original's line structure.
   A video replica is three clearly separated blocks — post copy / the video
   spec / numbers to fill in before publishing — never storyboard, body and
   placeholders mixed into one scattered block.
3. **Question posts stay question posts.** For question-style traffic-driving
   inspirations, replicate the question post itself in the same format
   (question + text image + hashtags). Do not convert it into an answer /
   promo post introducing the product.
4. **Numbers are sacred.** Unverified numbers stay as explicit placeholders
   until real data is pulled — never invented. Re-verify presence in your
   data source at post time: a case present one week can be gone the next
   (precedent: a case verified in the library on Nov 27 was absent on Dec 3,
   and its stored numbers went stale). Mark expired cases instead of posting
   them.

## Case library

Cases are counter-intuitive money-makers collected for marketing: the concept
sounds absurd or trivial while its ad / download numbers are
disproportionately large. Obvious big spenders (e.g. Temu) do not qualify.

- Categories: `product` （反常识产品） / `shop` (Shopify 店铺） / `ad` (Ad 广告）.
- **Keep the two number kinds strictly separate:** `key_metric` (third-party
  estimate + its source) vs `library_metric` (your own panel / library
  measurement). Post copy uses the panel figure so it matches the screenshot.
- **Case-generated drafts must not carry the case's discovery source** — no
  source-article link, no "case here" reference in the post body. The source
  stays only as case / record metadata. The post is pure marketing modelled
  on the benchmark posts, with only the feature link.

## Multi-platform adaptation

For a Xiaohongshu tutorial carousel, use the account's local style references
and follow [the image and copy checklist](references/xhs-carousel.md).

One draft can spawn separate drafts for X, Threads, Facebook, 小红书图文版
and 长文版 — each with its own status, leaving the original untouched. All
hard constraints carry over: numbers / facts never altered, links masked and
restored (see below), promo links get the UTM parameter, no source citations
in the body.

For a Threads prompt-column account, drafts follow that column's fixed
format: main post (three lines) + follow-up post with the full prompt. See
the `threads-daily-prompt` skill for sourcing.

## Record statuses

Only three: 草稿 / 已发布 / 已回收数据. Switching a record to 已发布 must
ask for the published post's link to backfill it.

## Environment-specific link handling

Some workbenches require protecting URLs during text transformation. Use reversible placeholders only for documented formatting requirements; restore links exactly and preserve existing query parameters when adding UTM values. Do not infer domain blocking from an opaque error or mask content to bypass a provider restriction. Inspect the actual error and stop after a bounded retry.

Publishing and external record writes follow the user's task authorization. A draft is not a published post; mark published only after verifying the returned or supplied permalink. Respect attribution requirements even when editorial source links are kept in metadata. Do not force a number into a post lacking relevant verified data.

## Report

When a replica is delivered, give the user: the draft (clean blocks, character
count for X), the two source links (inspiration entry + original post), and
any placeholders still needing real numbers. Never present a draft with a
stale or invented number as publishable.
