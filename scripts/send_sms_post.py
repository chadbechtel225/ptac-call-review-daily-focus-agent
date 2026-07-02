#!/usr/bin/env python3
"""
Sends the current weekday's WhatsApp campaign post as an SMS via the Twilio
REST API, so it can be forwarded/pasted into WhatsApp.

Reads posts from content/whatsapp-posts-3-week-campaign.json and matches
today's date (or --date YYYY-MM-DD) against the "date" field of each post.

Required environment variables:
  TWILIO_ACCOUNT_SID
  TWILIO_AUTH_TOKEN
  TWILIO_FROM_NUMBER   (a Twilio number, e.g. +15551234567)
  TWILIO_TO_NUMBER     (destination number, e.g. +12603364113)

Use --test to send the fixed verification message instead of a campaign
post. Only run --test once to confirm the Twilio connection works; do not
schedule it.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
import urllib.parse
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS_PATH = ROOT / "content" / "whatsapp-posts-3-week-campaign.json"

TEST_MESSAGE = "this is a test to verify zapier function and github repo"


def load_post_for_date(target: date) -> dict | None:
    data = json.loads(POSTS_PATH.read_text(encoding="utf-8"))
    for post in data["posts"]:
        if post["date"] == target.isoformat():
            return post
    return None


def send_sms(message: str) -> None:
    account_sid = os.environ["TWILIO_ACCOUNT_SID"]
    auth_token = os.environ["TWILIO_AUTH_TOKEN"]
    from_number = os.environ["TWILIO_FROM_NUMBER"]
    to_number = os.environ["TWILIO_TO_NUMBER"]

    url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json"
    payload = urllib.parse.urlencode(
        {"From": from_number, "To": to_number, "Body": message}
    ).encode()

    request = urllib.request.Request(url, data=payload, method="POST")
    credentials = f"{account_sid}:{auth_token}".encode()
    import base64

    request.add_header(
        "Authorization", "Basic " + base64.b64encode(credentials).decode()
    )
    request.add_header("Content-Type", "application/x-www-form-urlencoded")

    with urllib.request.urlopen(request) as response:
        body = json.loads(response.read())
        print(f"Sent. Twilio SID: {body.get('sid')}, status: {body.get('status')}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", help="Override target date (YYYY-MM-DD).")
    parser.add_argument(
        "--test",
        action="store_true",
        help="Send the one-time verification message instead of a campaign post.",
    )
    args = parser.parse_args()

    if args.test:
        send_sms(TEST_MESSAGE)
        return 0

    target = date.fromisoformat(args.date) if args.date else date.today()
    post = load_post_for_date(target)
    if post is None:
        print(f"No campaign post scheduled for {target.isoformat()}. Skipping send.")
        return 0

    send_sms(post["message"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
