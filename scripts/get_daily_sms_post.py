#!/usr/bin/env python3
"""
Selects today's WhatsApp training post and formats it for SMS/WhatsApp delivery.

Given the campaign start date below, this script figures out which of the 15
weekday posts corresponds to today, pulls the exact post body out of
content/whatsapp-posts-3-week-campaign.md, and prints it WhatsApp-ready
(plain text, single leading bold title line).

Exit code 1 means "not a campaign day" (weekend, before start, or after the
3-week campaign has finished) - callers should treat that as "skip sending".
"""

from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAMPAIGN_MD_PATH = ROOT / "content" / "whatsapp-posts-3-week-campaign.md"

CAMPAIGN_START_DATE = "2026-07-06"  # First Monday of the 3-week campaign.
TOTAL_POSTS = 15


def business_day_index(start: date, current: date) -> int | None:
    """Return 0-based weekday index since start, or None if current is a
    weekend or falls outside the 15 weekday campaign window."""
    if current < start or current.weekday() >= 5:
        return None
    days = 0
    d = start
    while d < current:
        if d.weekday() < 5:
            days += 1
        d = date.fromordinal(d.toordinal() + 1)
    if days >= TOTAL_POSTS:
        return None
    return days


HEADING_RE = re.compile(r"^## (\w+) Focus: (.+)$")


def extract_post(markdown: str, day_name: str, occurrence: int) -> str:
    """Extract the Nth (0-based) "## {day_name} Focus: ..." section body."""
    lines = markdown.splitlines()
    matches_seen = 0
    start_idx = None
    title = None
    for i, line in enumerate(lines):
        m = HEADING_RE.match(line)
        if m and m.group(1) == day_name:
            if matches_seen == occurrence:
                start_idx = i + 1
                title = m.group(2)
                break
            matches_seen += 1

    if start_idx is None:
        raise ValueError(f"No {day_name} section found for occurrence {occurrence}")

    body_lines = []
    for line in lines[start_idx:]:
        if line.strip() == "---" or line.startswith("## "):
            break
        body_lines.append(line)

    body = "\n".join(body_lines).strip()
    return f"*{title.strip()}*\n\n{body}"


def main() -> int:
    start = date.fromisoformat(CAMPAIGN_START_DATE)
    today = date.today()
    idx = business_day_index(start, today)

    if idx is None:
        print("NOT_A_CAMPAIGN_DAY", file=sys.stderr)
        return 1

    day_name = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"][idx % 5]
    occurrence = idx // 5  # which of the 3 weeks this weekday belongs to

    markdown = CAMPAIGN_MD_PATH.read_text(encoding="utf-8")
    post = extract_post(markdown, day_name, occurrence)
    print(post)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
