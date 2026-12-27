#!/usr/bin/env python3
"""Assemble canonical LinkedIn archive JSONs from Bright Data snapshot records.

Usage: assemble_brightdata.py <snapshot_json_file> [--dry-run]

Input is the brightdata.py helper output ({"http_status":..., "response":[...]})
or a bare JSON list of records from dataset gd_lyy3tktm25m4avu764
(LinkedIn posts, discover_by=profile_url).

Writes LinkedIn/posts/post_<activity_id>.json for records not already in the
archive. Never overwrites an existing file. Prints one line per record.

Mapping notes (verified 2026-12-23):
- text: original_post_text (paragraph breaks preserved), else post_text,
  else headline (image posts can have null post_text with the text in headline).
- posted_at: exact date_posted, posted_at_approx false, hint null.
- comments: top_visible_comments only (logged-out top comments). The
  displayed num_comments is kept as comment_count even when fewer comments
  were visible; the shortfall is reported, not hidden.
- post_type: article_share when external_link_data is present, else original.
  Bright Data does not reliably distinguish reshares.
"""
import html
import json
import re
import os
import sys
from datetime import datetime, timezone

REPO = os.path.expanduser("~/workspace/ai_management")
POSTS_DIR = os.path.join(REPO, "LinkedIn", "posts")
AUTHOR = {
    "name": "Horace Chan",
    "profile_url": "https://www.linkedin.com/in/horacechan",
    "headline": "Expert in applying AI in verification",
}


def strip_markup(text):
    # Bright Data sometimes embeds raw HTML link markup in the text fields.
    text = re.sub(r'<a\b[^>]*>(.*?)</a>', r'\1', text, flags=re.S)
    text = re.sub(r'<[^>]+>', '', text)
    return text


def load_records(path):
    with open(path) as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("response", data)
    if isinstance(data, dict):
        data = data.get("data", [data])
    return data


def clean_profile_url(url):
    if not url:
        return None
    url = url.split("?")[0]
    # normalize locale subdomains (pt.linkedin.com -> www.linkedin.com)
    if "linkedin.com/in/" in url:
        slug = url.split("linkedin.com/in/")[1].strip("/")
        return f"https://www.linkedin.com/in/{slug}/"
    return url


def convert_comment(c):
    profile = clean_profile_url(c.get("use_url"))
    return {
        "comment_id": c.get("comment_id"),
        "author": {
            "name": c.get("user_name"),
            "profile_url": profile,
            "headline": c.get("user_title"),
        },
        "is_author_reply": profile == "https://www.linkedin.com/in/horacechan/",
        "posted_at": c.get("comment_date"),
        "posted_at_hint": None,
        "posted_at_approx": False,
        "text": strip_markup(html.unescape(c.get("comment") or "(image-only comment)")),
        "likes": c.get("num_reactions") or 0,
        "replies": [],
    }


def convert_record(r, scraped_at):
    activity_id = str(r["id"])
    text = strip_markup(html.unescape(r.get("original_post_text") or r.get("post_text") or r.get("headline") or ""))
    ext = r.get("external_link_data")
    if ext:
        post_type = "article_share"
        shared_article = {
            "title": ext.get("title") if isinstance(ext, dict) else None,
            "url": ext.get("url") if isinstance(ext, dict) else None,
        }
    else:
        post_type = "original"
        shared_article = None
    comments = [convert_comment(c) for c in (r.get("top_visible_comments") or [])]
    return {
        "activity_id": activity_id,
        "url": f"https://www.linkedin.com/feed/update/urn:li:activity:{activity_id}/",
        "author": AUTHOR,
        "posted_at": r.get("date_posted"),
        "posted_at_hint": None,
        "posted_at_approx": False,
        "post_type": post_type,
        "shared_article": shared_article,
        "reshared_post": None,
        "text": text,
        "likes": r.get("num_likes") or 0,
        "reposts": 0,
        "comment_count": r.get("num_comments") or 0,
        "comments": comments,
        "scraped_at": scraped_at,
        "source": "brightdata",
    }


def main(argv):
    dry = "--dry-run" in argv
    records = load_records(argv[1])
    scraped_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    added = skipped = 0
    for r in sorted(records, key=lambda x: x.get("date_posted") or ""):
        post = convert_record(r, scraped_at)
        path = os.path.join(POSTS_DIR, f"post_{post['activity_id']}.json")
        if os.path.exists(path):
            print(f"skip existing {post['activity_id']}")
            skipped += 1
            continue
        if not post["text"].strip():
            print(f"WARN empty text {post['activity_id']} - not writing")
            continue
        shortfall = post["comment_count"] - len(post["comments"])
        note = f" comment_shortfall={shortfall}" if shortfall > 0 else ""
        print(
            f"add {post['activity_id']} {post['posted_at']} "
            f"comments {len(post['comments'])}/{post['comment_count']}{note} "
            f"| {post['text'][:55].replace(chr(10), ' ')}"
        )
        if not dry:
            with open(path, "w") as f:
                json.dump(post, f, indent=1, ensure_ascii=False)
                f.write("\n")
        added += 1
    print(f"added={added} skipped={skipped} dry_run={dry}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
