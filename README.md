# productivity-skills

Reusable scheduled-task skills, distilled from real daily work. Each skill is
a complete, self-contained playbook for one recurring job: what it does, what
to configure, and the rules learned the hard way — so another AI can pick it
up and run it without rediscovering the mistakes.

## Skills

| Skill | What it does | Schedule |
|---|---|---|
| [`skills/denote-daily-support-triage`](skills/denote-daily-support-triage/SKILL.md) | Weekday customer-complaint triage: read the support mailbox, the user-chat inbox and an order-feedback sheet, reply to customers in a natural human tone, log manual-handling items (cancellations, refunds, billing checks) into a triage table, and on Fridays add a weekly feedback summary aimed at reducing cancellations and refunds. | Mon–Fri 10:00 |
| [`skills/threads-daily-prompt`](skills/threads-daily-prompt/SKILL.md) | Daily topic picks for a Threads column sharing AI image prompts: find 3 trending, reproducible photo-restyle plays from real social posts, save them as inspirations only (never write the post). | Daily morning |
| [`skills/social-content-replica`](skills/social-content-replica/SKILL.md) | Social marketing replication: save imitable social content as inspirations, replicate it in a benchmark account's tone with real numbers from your own data, keep drafts short and readable, and syndicate one draft across X, Threads, Facebook and Xiaohongshu. | On demand |
| [`skills/shorts-production`](skills/shorts-production/SKILL.md) | Produce a YouTube Short from verified product picks: verify in ad libraries, write a listicle script, download ad demo clips, generate on-camera presenter segments, assemble locally with ffmpeg, iterate to an approved cut, ship a publish pack. | On demand |

## How to use

1. Copy the skill folder you want into your agent's skills directory.
2. Fill in the **Configuration** table at the top of its `SKILL.md` — every
   placeholder (`SUPPORT_MAILBOX_URL`, `CHAT_INBOX_URL`, `TRIAGE_TABLE_URL`,
   …) must point at your own accounts, inboxes and tables. The examples in
   the docs are from a real deployment (Denote + Threads `@ammiamia_`); they
   show the shape, not your data.
3. Create the scheduled task with the schedule in the skill, using your
   agent's scheduler, and point it at the skill's instructions.
4. Let the first run happen while you watch: check its replies and its table
   entries before trusting it unattended.

## Principles these skills share

- **Read the whole thread before replying.** Never ask for information the
  customer already gave, never resend steps already sent.
- **Templates are policy, not copy-paste text.** Every reply is written fresh
  from context; short, direct, and aimed at solving the problem.
- **Never promise** a refund, cancellation or restored entitlement before
  verification, and never ask for a full card number — payment email and card
  last 4 only.
- **One row per user, earliest occurrence only.** Repeated reports from the
  same user collapse into one entry with a note like `(4 reports, latest
  contact 2026-12-01)`.
- **Replying without logging is a miss.** Anything needing manual handling is
  recorded in the triage table in the same run as the reply.

## Contributing

Add a skill by copying an existing folder's structure: a `SKILL.md` with
frontmatter (`name`, `description`), a Configuration table, a Schedule
section, the rules, and the report format. Keep user-specific URLs and
accounts as placeholders — no real inboxes, doc links or customer data in
this repo.
