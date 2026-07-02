# PTAC Call Review Daily Focus Agent

This repository is a structured knowledge base for an AI agent that generates accurate daily WhatsApp training posts for Precision Tune Auto Care call performance improvement.

The campaign is built from monthly call review data and focuses on:

- Required phone greeting compliance
- Professional first impressions
- Affirmative and confident language
- Active listening and clarifying questions
- Tone, warmth, clarity, and conciseness
- Strong call closure and appointment confirmation
- Automotive Hospitality standards

## Required Answering Procedure

Every customer phone call must be answered exactly like this:

> Thank you for choosing Precision Tune Auto Care, my name is [employee’s name], who do I have the pleasure of speaking with?

This greeting is strict, trained, and expected. It is not optional.

## Agent Usage

Attach this repository as source context to the AI agent that produces daily WhatsApp posts. The agent should read:

1. `prompts/daily-focus-agent-prompt.md`
2. `data/call-review-monthly-2026-06.json`
3. `data/weekly-focus-plan.json`
4. `content/whatsapp-posts-3-week-campaign.md`
5. `schemas/daily-post-output.schema.json`

## Expected Agent Behavior

The agent should generate one daily WhatsApp post Monday through Friday for 3 weeks, aligned to the current week/day focus.

Each post should include:

- Short bold title
- Direct coaching message
- One behavior to practice that day
- “Today’s challenge” statement
- Encouragement connected to Automotive Hospitality

## Campaign Title

**Own the First 10 Seconds. Control the Last 30 Seconds.**

## Leadership Principle

Customers should feel welcomed, heard, guided, and confident before their vehicle ever enters the bay.

## Campaign Schedule

- Start date: **Monday, 2026-07-06**
- Cadence: one post every weekday for 3 weeks (15 posts total)
- End date: Friday, 2026-07-24
- Full schedule with ready-to-send text: `content/whatsapp-posts-3-week-campaign.json`

## SMS Delivery (copy/paste into WhatsApp)

Each day's post is sent by SMS to `2603364113` so it can be copied and pasted into WhatsApp.

**Send time:** the campaign brief left the send time/timezone as placeholders. This repo defaults to **7:45 AM America/New_York (Eastern)** — update `.github/workflows/whatsapp-campaign-sms.yml`'s cron expression (and `scripts/send_sms_post.py` if needed) once the actual time/timezone is confirmed.

Two delivery paths are available:

1. **Zapier (Twilio "Send SMS" action)** — the connected app used to fulfill this request live. As of this run, the Twilio connection in Zapier needs to be re-authenticated before any message (including the verification test) can send. Re-auth here, then retry: https://mcp.zapier.com/mcp/servers/29450d7b-e15e-4087-856e-360e8b23bd1b/app-auth/TwilioCLIAPI
   - To replicate this as a self-running Zap (so it doesn't depend on an active agent session): create a Zap with a **Schedule by Zapier** trigger (weekdays, the confirmed time) → **Twilio: Send SMS** action, `To` = `2603364113`, `Message` = the matching `message` field from `content/whatsapp-posts-3-week-campaign.json` for that date, `Send Large Messages?` = **Yes** (posts run 150–250 words, longer than a single 160-character SMS segment).
2. **GitHub Actions workflow** (`.github/workflows/whatsapp-campaign-sms.yml`) — a durable fallback that calls the Twilio REST API directly on the same schedule, so delivery doesn't depend on any single chat session staying alive for 3 weeks. Requires these repository secrets: `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM_NUMBER`, `TWILIO_TO_NUMBER` (`+12603364113`). Trigger it manually with `test: true` to send the one-time verification message ("this is a test to verify zapier function and github repo") — send it only until the connection is confirmed working, then don't re-trigger the test.
