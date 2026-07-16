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

## Send Schedule

`data/campaign-send-schedule.json` maps all 15 posts to calendar send dates, starting Monday
2026-07-20 (three consecutive weekday-only weeks, 15 total posts, verified against
`data/weekly-focus-plan.json`). `send_time_local` and `timezone` are left as placeholders in that
file pending confirmation of the actual posting time and time zone.

## Zapier SMS Integration Status

- A one-time verification message ("this is a test to verify zapier function and github repo") was
  sent via the **SMS by Zapier** action to +12603364113 and confirmed delivered to the carrier
  (queued, message id `SM9e840088e382d2e36fb2bb59e958101d`). That test is not repeated.
- **SMS by Zapier** truncates messages longer than ~153 characters. Every post in the campaign is
  longer than that (342-692 characters), so sending the full posts through this action as currently
  configured will cut them off.
- The connected **Twilio** action supports long messages (up to 1600 characters via
  `split_message`), which comfortably fits every post, but its Zapier connection is currently
  missing authorization (`Authorization account_id missing for Twilio`) and needs to be
  reconnected in Zapier before it can send.
- True unattended delivery across all 3 weeks should be driven by a native Zapier schedule trigger
  (e.g. "Schedule by Zapier") reading from `data/campaign-send-schedule.json`, rather than this
  agent's own session-scoped scheduler, which is not durable across the full campaign window.
