#!/usr/bin/env python3
"""
PTAC Daily Call Training — SMS Delivery Script
Reads today's campaign post from data/campaign-posts.json and sends it
via Twilio SMS to the configured recipient so it can be copied and
pasted into the WhatsApp training group.

Required environment variables:
  TWILIO_ACCOUNT_SID   — Twilio account SID (from console.twilio.com)
  TWILIO_AUTH_TOKEN    — Twilio auth token
  TWILIO_FROM_NUMBER   — Your Twilio phone number (e.g. +12223334444)

Optional:
  SMS_RECIPIENT        — Override the default recipient in campaign-posts.json
  DRY_RUN              — Set to "true" to print the post without sending
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
import urllib.parse
import urllib.error
import base64
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS_PATH = ROOT / "data" / "campaign-posts.json"


def load_campaign() -> dict:
    return json.loads(POSTS_PATH.read_text(encoding="utf-8"))


def find_todays_post(campaign: dict) -> dict | None:
    today_str = date.today().isoformat()
    for post in campaign["posts"]:
        if post["date"] == today_str:
            return post
    return None


def send_sms(account_sid: str, auth_token: str, from_number: str, to_number: str, body: str) -> dict:
    url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json"
    credentials = base64.b64encode(f"{account_sid}:{auth_token}".encode()).decode()
    data = urllib.parse.urlencode({
        "From": from_number,
        "To": to_number,
        "Body": body,
    }).encode()
    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("Authorization", f"Basic {credentials}")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def main() -> None:
    campaign = load_campaign()
    post = find_todays_post(campaign)

    if not post:
        today = date.today().isoformat()
        print(f"No post scheduled for today ({today}). Campaign runs {campaign['campaign_start']} through 2026-07-18 on weekdays.")
        sys.exit(0)

    message = (
        f"--- PTAC TRAINING POST | {post['weekday'].upper()}, {post['date']} ---\n\n"
        f"{post['post']}\n\n"
        f"--- Copy and paste into WhatsApp ---"
    )

    dry_run = os.environ.get("DRY_RUN", "false").lower() == "true"
    if dry_run:
        print("DRY RUN — message that would be sent:\n")
        print(message)
        sys.exit(0)

    account_sid = os.environ.get("TWILIO_ACCOUNT_SID", "")
    auth_token = os.environ.get("TWILIO_AUTH_TOKEN", "")
    from_number = os.environ.get("TWILIO_FROM_NUMBER", "")
    to_number = os.environ.get("SMS_RECIPIENT", campaign.get("sms_recipient", ""))

    missing = [k for k, v in {
        "TWILIO_ACCOUNT_SID": account_sid,
        "TWILIO_AUTH_TOKEN": auth_token,
        "TWILIO_FROM_NUMBER": from_number,
    }.items() if not v]

    if missing:
        print(f"ERROR: Missing required environment variables: {', '.join(missing)}", file=sys.stderr)
        print("Set them as repository secrets in GitHub: Settings → Secrets → Actions.", file=sys.stderr)
        sys.exit(1)

    to_number_e164 = "+" + to_number.lstrip("+").replace("-", "").replace(" ", "")

    print(f"Sending post: Week {post['week']}, Day {post['day']} — {post['title']}")
    print(f"To: {to_number_e164}")

    try:
        result = send_sms(account_sid, auth_token, from_number, to_number_e164, message)
        print(f"Sent. Message SID: {result.get('sid')} | Status: {result.get('status')}")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"Twilio error {e.code}: {body}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
