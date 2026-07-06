# Zapier SMS Delivery for the WhatsApp Campaign

This document tracks the automation that texts each day's WhatsApp-ready post
to a phone so it can be copied and pasted into the WhatsApp group/broadcast.

Recipient: `2603364113` (sent as `+12603364113`, US country code).

## Status: Blocked on Zapier connection setup

Two SMS-capable apps are enabled on this Zapier MCP connection:

| App | Result |
|---|---|
| **Twilio** ("Send SMS" action) | Can send to any `to_number`, which is required here. Attempted a live test send and got: `Authentication required for Twilio` — the Twilio account is not authenticated in this Zapier connection. |
| **SMS by Zapier** ("Send SMS" action) | Only supports texting the number tied to the Zapier account owner's own notification settings — it does not accept an arbitrary recipient number, so it cannot reach `2603364113` as a generic target. |

**Action needed from you before any message can go out:**

1. Authenticate Twilio in Zapier: `https://mcp.zapier.com/mcp/servers/29450d7b-e15e-4087-856e-360e8b23bd1b/app-auth/TwilioCLIAPI`
   (connect the Twilio account/sub-account that owns the sending number).
2. Confirm which Twilio phone number to send **from** (`from_number`).
3. Confirm the daily send **time and timezone** for the campaign (the original
   request left these as placeholders).

## One-time verification message

Per instructions, the very first send through this pipeline must be a plain
verification text — not a campaign post:

> this is a test to verify zapier function and github repo

Send it exactly once, confirm it arrives, and never send it again after that.
A live attempt during setup failed at the Twilio auth step above, so this
test has **not** been delivered yet. Once Twilio is authenticated, re-run the
test send before turning on the daily campaign sends.

## Daily campaign schedule (15 weekday posts)

`scripts/generate_daily_post.py` resolves "today's" post from
`data/weekly-focus-plan.json` using `CAMPAIGN_START_DATE` (currently set to
Monday 2026-07-06). Full post text lives in
`content/whatsapp-posts-3-week-campaign.md`. Assuming a 2026-07-06 start:

| # | Date | Week | Focus |
|---|---|---|---|
| 1 | Mon 2026-07-06 | 1 | The Greeting Is the Standard |
| 2 | Tue 2026-07-07 | 1 | Say It Clearly |
| 3 | Wed 2026-07-08 | 1 | Your Name Matters |
| 4 | Thu 2026-07-09 | 1 | Get and Use the Customer's Name |
| 5 | Fri 2026-07-10 | 1 | Greeting Audit |
| 6 | Mon 2026-07-13 | 2 | Let the Customer Finish |
| 7 | Tue 2026-07-14 | 2 | Ask Better Questions |
| 8 | Wed 2026-07-15 | 2 | Paraphrase the Concern |
| 9 | Thu 2026-07-16 | 2 | Listen for the Real Need |
| 10 | Fri 2026-07-17 | 2 | Patience Wins Trust |
| 11 | Mon 2026-07-20 | 3 | Say It Cleaner |
| 12 | Tue 2026-07-21 | 3 | Warmth Is Not Optional |
| 13 | Wed 2026-07-22 | 3 | Replace Weak Words |
| 14 | Thu 2026-07-23 | 3 | Confirm the Next Step |
| 15 | Fri 2026-07-24 | 3 | Finish With Confidence |

If the actual go-live Monday differs, update `CAMPAIGN_START_DATE` in
`scripts/generate_daily_post.py` and shift the dates above accordingly; the
week/day topic sequence itself does not change.

## Recommended automation shape (once unblocked)

Use the Twilio **Send SMS** action with:

- `to_number`: `+12603364113`
- `from_number`: the confirmed Twilio sending number
- `split_message`: `yes` (posts run 150–250 words, well over the 160-char
  single-SMS limit, so this must be on to avoid truncation)
- `message`: that day's full post text from
  `content/whatsapp-posts-3-week-campaign.md`

Trigger it once per weekday at the confirmed time/timezone, either with a
Zapier "Schedule by Zapier" trigger feeding the Twilio step, or with a daily
scheduled agent run that reads `scripts/generate_daily_post.py`'s output and
calls the Twilio action with that day's post.
