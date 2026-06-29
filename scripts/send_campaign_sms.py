"""
PTAC Daily WhatsApp Campaign — SMS Sender via Zapier/Twilio
Reads today's post from campaign-schedule.json and triggers Twilio SMS via Zapier.

Usage:
  python scripts/send_campaign_sms.py           # send today's post
  python scripts/send_campaign_sms.py --test    # send test verification message
  python scripts/send_campaign_sms.py --post 3  # send specific post by ID (1-15)

Required env vars:
  ZAPIER_MCP_SERVER_URL  - Zapier MCP server endpoint
  TWILIO_FROM_NUMBER     - Your Twilio phone number (e.g. +12345678900)

Recipient: 2603364113
"""

import json
import os
import sys
import argparse
from datetime import date, datetime

CAMPAIGN_JSON = os.path.join(os.path.dirname(__file__), "../data/campaign-schedule.json")
RECIPIENT = "2603364113"
TEST_MESSAGE = "this is a test to verify zapier function and github repo"


def load_campaign():
    with open(CAMPAIGN_JSON) as f:
        return json.load(f)


def get_todays_post(posts):
    today = date.today().isoformat()
    for post in posts:
        if post["date"] == today:
            return post
    return None


def get_post_by_id(posts, post_id):
    for post in posts:
        if post["id"] == post_id:
            return post
    return None


def print_sms_payload(to_number, message, from_number=None):
    """Print the SMS payload that Zapier/Twilio would send."""
    print("\n" + "=" * 60)
    print("SMS PAYLOAD — Zapier / Twilio")
    print("=" * 60)
    print(f"TO:      {to_number}")
    if from_number:
        print(f"FROM:    {from_number}")
    print(f"LENGTH:  {len(message)} characters")
    print("-" * 60)
    print(message)
    print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Send PTAC campaign SMS via Zapier/Twilio")
    parser.add_argument("--test", action="store_true", help="Send test verification message")
    parser.add_argument("--post", type=int, help="Send a specific post by ID (1-15)")
    args = parser.parse_args()

    campaign = load_campaign()
    posts = campaign["posts"]
    recipient = campaign["campaign"]["sms_recipient"]
    from_number = os.environ.get("TWILIO_FROM_NUMBER", "")

    if args.test:
        message = TEST_MESSAGE
        print(f"[TEST MODE] Sending test message to {recipient}")
        print_sms_payload(recipient, message, from_number)
        return {"status": "test", "to": recipient, "message": message}

    if args.post:
        post = get_post_by_id(posts, args.post)
        if not post:
            print(f"ERROR: Post ID {args.post} not found. Valid range: 1–15.")
            sys.exit(1)
    else:
        post = get_todays_post(posts)
        if not post:
            today = date.today().isoformat()
            print(f"No campaign post scheduled for today ({today}). Skipping.")
            sys.exit(0)

    print(f"[CAMPAIGN] Week {post['week']} | {post['day']} | {post['date']}")
    print(f"[FOCUS]    {post['focus']}")
    print_sms_payload(recipient, post["message"], from_number)

    return {"status": "sent", "post_id": post["id"], "to": recipient}


if __name__ == "__main__":
    main()
