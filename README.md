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

## Delivery: Daily SMS via Zapier

Each weekday post is sent as an SMS to **2603364113** so it can be copied and pasted into WhatsApp.

- **Campaign window:** Monday, July 6, 2026 through Friday, July 24, 2026 (15 weekdays, 3 weeks).
- **Send time:** 8:00 AM America/New_York (Eastern) on each weekday. This time/timezone was not specified in the original request, so it was chosen as a reasonable default — say the word and it can be changed in one line.
- **Selector script:** `scripts/get_daily_sms_post.py` computes which of the 15 posts belongs to "today" and prints it formatted for WhatsApp (bold title + body). It exits with code 1 on weekends or outside the campaign window, which the workflow treats as "skip sending."
- **Scheduler:** `.github/workflows/whatsapp-campaign-sms.yml`, a GitHub Actions cron workflow (`0 12 * * 1-5` UTC = 8:00 AM ET). This runs independently of any chat session, so it keeps sending for the full 3 weeks.
- **SMS test:** Verified working — a one-time test SMS ("this is a test to verify zapier function and github repo") was sent successfully via Zapier's "SMS by Zapier: Send SMS" action. It will not be sent again now that it's confirmed working.

### One-time setup still required

The chat session that built this can fire one-off SMS sends via Zapier, but it cannot create a new multi-step Zap (a schedule trigger wired to an action) — that has to be built once in the Zapier dashboard:

1. In Zapier, create a Zap: trigger **Webhooks by Zapier → Catch Hook**, action **SMS by Zapier → Send SMS**. Map the SMS message field to the webhook's `message` field.
2. Copy the Catch Hook's webhook URL.
3. In this repo: **Settings → Secrets and variables → Actions → New repository secret**, named `ZAPIER_SMS_WEBHOOK_URL`, value = that URL.

Until that secret is added, the workflow will fail with a clear error on each scheduled run instead of silently doing nothing.
