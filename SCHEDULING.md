# Campaign Scheduling & SMS Delivery

## Campaign dates

**Own the First 10 Seconds. Control the Last 30 Seconds.**
15 posts, Monday-Friday, **July 6 - July 24, 2026**.

| Week | Theme | Dates |
|---|---|---|
| 1 | Required Greeting + Professional First Impression | Jul 6 - Jul 10 |
| 2 | Active Listening + Clarifying Questions | Jul 13 - Jul 17 |
| 3 | Clarity, Warmth, and Strong Call Closure | Jul 20 - Jul 24 |

`scripts/generate_daily_post.py` uses `CAMPAIGN_START_DATE = "2026-07-06"` to compute which post corresponds to "today."

## SMS delivery via Zapier/Twilio

Each day's post is delivered by SMS to **2603364113** (so it can be copied into WhatsApp) via a Twilio "Send SMS" action connected through Zapier MCP. The full 15-post schedule and send logic live in the Zapier skill `ptac-daily-whatsapp-post-sms`.

### Open items that need your input

1. **Twilio is not currently authenticated** in the connected Zapier account. No SMS (including the one-time verification test) can send until this is fixed. Reconnect at the URL Zapier returns when a send is attempted, or via https://mcp.zapier.com.
2. **Send time and time zone were not specified** in the original request (the brief left `[INSERT TIME]` / `[INSERT TIME ZONE]` blank). The skill defaults to **8:00 AM America/New_York** — change this if a different time/zone is wanted.
3. **Nothing self-triggers.** A Zapier "skill" is a reusable instruction set an agent follows when invoked — it is not a standalone recurring Zap. For the 15 messages to actually go out unattended on their dates, one of the following is still needed:
   - A Zap built directly in the Zapier UI: **Schedule by Zapier** (weekdays, chosen time) → **Twilio: Send SMS**, with the message text pulled from a source Zapier can read on each run (e.g., a Google Sheet with one row per date), or
   - A recurring trigger (e.g., a daily scheduled Claude Code session) that invokes the `ptac-daily-whatsapp-post-sms` skill each weekday morning.

Once Twilio is reconnected and a trigger mechanism is chosen, the one-time verification text ("this is a test to verify zapier function and github repo") should be sent exactly once to confirm the pipeline, then never sent again — this is already encoded as a constraint in the skill.
