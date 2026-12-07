---
name: denote-daily-support-triage
description: Daily customer-complaint triage for a SaaS product — read the support mailbox, the user-chat inbox and an order-feedback sheet every weekday morning, reply to customers in a natural, human tone, log anything needing manual handling (cancellations, refunds, billing checks) into a triage table, and on Fridays add a weekly feedback summary aimed at reducing cancellations and refunds.
---

# Daily Support Triage

A scheduled task that handles customer complaints every weekday morning, so nothing sits unanswered and everything needing a human's hands lands in one triage table.

## Configuration (fill in before first use)

| Placeholder | What it is | Example |
|---|---|---|
| `SUPPORT_MAILBOX_URL` | Support mailbox (unread view) | `https://qiye.aliyun.com/...` (Aliyun enterprise mail) |
| `CHAT_INBOX_URL` | User-chat / support inbox | `https://denote.feedlog.ai/dashboard/inbox` (FeedLog) |
| `FEEDBACK_SHEET_URL` | Order-feedback collection sheet | A Google Sheet collecting user order feedback |
| `TRIAGE_TABLE_URL` | Manual-handling triage table | An Alidocs / Notion / Sheet table with columns: user email, reason, extra info (card last 4), action needed (cancel/refund), email time, link |
| `REPLY_TEMPLATES_PATH` | Reply playbook file | `references/reply-templates.md` in this skill |
| `PRODUCT_NAME` | Your product | Denote |
| `TEST_ACCOUNTS` | Accounts that are your own testing | e.g. a conversation named after yourself |

## Execution scope

Schedules below are examples, not installed automations. Run once unless recurring execution is requested; confirm timezone and successful scheduler creation. Configure destinations and action scope first. Without authorization to send or save, deliver drafts/proposed records instead. Verify writes before reporting success.

## Schedule

- **When:** Monday–Friday, 10:00 local time.
- **Kind:** recurring agent task (`weekly`, `dow: [Mon, Tue, Wed, Thu, Fri]`, `time: 10:00`, `timing: exact`).
- **Delivery:** one short report to the main chat after each run.

## Sources (only process what is new since the last run)

Keep durable per-item state keyed by source ID: read, reply confirmed, triage logged. Advance a source watermark only after all fetched items are accounted for. On partial failure resume the incomplete step; verify sent history before retrying an uncertain send. Unread status alone is not a reliable processing ledger.

1. **Support mailbox** (`SUPPORT_MAILBOX_URL`) — read unread mail. Open it in the user's own browser, where the account is already signed in.
2. **Chat inbox** (`CHAT_INBOX_URL`) — handle unhandled / unreplied conversations. The entry link is just an entry point; process the whole inbox, not one conversation.
3. **Feedback sheet** (`FEEDBACK_SHEET_URL`) — read newly added rows. If a row has contact info and needs a reply, reply through that channel; if it only needs internal handling, log it in the triage table.

## Reply rules (the core of this skill)

- **Read the whole thread first.** Before replying, read the full conversation / email chain from the start: what the customer said, what information they already gave (payment email, card last 4, screenshots), what support or an AI already replied, what was promised, and where things are stuck. Never ask again for information they already gave. Never resend steps or links already sent.
- **Reply like a human agent joining the conversation.** Continue from the context; only say what this step needs. No fixed opening line every time (never start every reply with "Hi, we're sorry about this"), no numbered steps unless the customer genuinely needs steps, no "This is a reply from a human support representative" or anything that announces humanness, no piled-up pleasantries. If the customer waited a long time or was promised something before, acknowledge that specifically first.
- **Short, and aimed at solving the problem.** No long essays, no pasted templates. Reply in the customer's language. English replies should read like a native speaker wrote them — natural, direct, no translated-sounding phrasing, no template sentence shapes.
- **Templates are policy, not copy-paste text.** `references/reply-templates.md` defines *what to ask and what never to promise* (refund, cancel, duplicate charge, invoice, plugin reinstall, payment-method change, troubleshooting, dispute). Use its content; write each reply fresh.
- **Check before replying.** Confirm no colleague has already replied in that thread. If the same customer appears in both mail and chat, reply once, in the newest channel, and note the merge in the report.
- **Never promise** a refund, a cancellation, or a restored entitlement before billing verification — only promise escalation to a human / finance check. **Never ask for a full card number** — only the payment email (not the registered account email) and the card's last 4 digits.
- If the customer only says "I want to talk to a human" without stating the problem, ask what they need and which email the subscription uses.
- **Skip test accounts** (`TEST_ACCOUNTS`): conversations from your own testing accounts are not real customers — don't reply to them and don't log them.

## Manual handling: reply, then log in the same run

Anything needing real backend action — actual cancellation, actual refund, billing investigation, account lookup, feature request, security report — goes into the triage table (`TRIAGE_TABLE_URL`) **in the same run, right after replying**. Replying without logging is a miss.

- Columns: user email, reason, extra info provided (card last 4), action needed (cancel subscription / refund), email time, link.
- Preserve existing cells. Append a linked update/comment for new evidence; if unavailable, append a linked follow-up row rather than overwriting prior information.
- **One row per user and unresolved issue.** Merge repeated reports of the same issue, retaining the earliest timestamp; keep unrelated new issues separate. The same user may report from mail, chat and the feedback sheet — record only the earliest one. If they reported many times, add a note after the email, e.g. `user@example.com (4 reports, latest contact 2026-12-01)`. Reason follows the earliest report; if the latest report adds key new information (e.g. "will file a dispute within 48 hours"), append half a sentence to the reason.
- **Separate the handling table from the requirements table.** Cancellations, refunds and billing checks go to the triage table; feature requests, optimisations, bugs and security reports go to a separate requirements sheet (e.g. "DN - 需求&B&T") in the same document — one row per requirement, repeats noted, never duplicated. New requirements go at the **top** of the sheet (insert below the header, newest first), never appended at the bottom.
- **Attachments: screenshots go in, videos stay linked.** If a report includes screenshots, download and insert them into the row's screenshot column (the handling table has one; if the requirements sheet has none, put the image next to the problem description or add a column). If it includes a video, don't embed it — note "video attached, see original mail / conversation" with a link to it. Only sync evidence the customer attached to explain the problem; never paste full card numbers from payment screenshots into a table — last 4 digits only.
- In the original channel, send only a short holding reply (for refund/cancel: reason + payment email + card last 4), saying it is escalated for manual review. Promise no outcome and no timeline.

## Friday add-on: weekly feedback summary

On Fridays, after the day's triage, also produce a weekly summary from **this Monday–Friday only**:

1. **Top 5 most-reported issues** — one line each + count this week + 1–2 representative users + link.
2. **Optimisations to reduce cancellations/refunds** — for each top issue, what could concretely change (product flow, prompt copy, billing logic, self-service entry), one or two sentences each, and which kind of cancellation/refund it should reduce.
3. **Valuable new product needs** — features or improvements worth building, ranked by value, with who asked and what problem it solves.
4. **Things to fix** — clear bugs or experience breaks (e.g. invoice download failing, download feature broken, plan status out of sync, cancel flow not working), with impact and reproduction clues.
5. **Week-over-week comparison** (if a previous summary exists): what grew, what shrank, what is new.

Count each user once (same dedupe rule as the table). Base every suggestion on real feedback; mark anything uncertain as "to confirm", never as fact. The summary is analysis only — don't contact customers, change the product, or edit the table from it.

## Report

After each run, send one short report to the main chat: how many replied (sender + one-line outcome each), how many rows logged to the triage table (what needs manual handling), and anything needing an immediate decision (e.g. a 48-hour dispute deadline). If there is nothing new, one line suffices. On Fridays, attach the weekly summary (a second message is fine). Keep run logs and watermarks in the task's hidden files, never in the user-facing documents.
