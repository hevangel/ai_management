#!/usr/bin/env python3
"""Assemble daily per-post JSONs for the 2026-12-03 run (3 new posts).

Input: ~/workspace/linkedin-archive-daily/daily_2026-12-03_posts.json
       (browser extraction; 3 posts) plus
       ~/workspace/linkedin-archive-daily/daily_2026-12-03_comments_<aid>.json
       for any post with comment_count > 0.
Normalization mirrors LinkedIn/tools/assemble_round4.py: relative hints
converted to approximate ISO dates anchored at scraped_at, flagged
posted_at_approx; author fixed to the archive owner; refuses to
overwrite an existing post file. The feed hints this run carry a
trailing bullet separator ("7h •", "7h • Edited •"), which clean_hint
strips for derivation only (the stored hint stays verbatim).

Usage: python3 LinkedIn/tools/assemble_2026-12-03.py  (run from repo root)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assemble import approx_posted_at, parse_iso, OWNER_URL  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "posts"
WORK = Path.home() / "workspace" / "linkedin-archive-daily"
SRC = WORK / "daily_2026-12-03_posts.json"

SCRAPED_AT = "2026-12-03T14:53:00Z"  # feed pull 14:45-14:53 UTC
AUTHOR = {
    "name": "Horace Chan",
    "profile_url": OWNER_URL,
    "headline": "Expert in applying AI in verification",
}

_LEADING_EDITED = re.compile(r"^\(edited\)\s*", re.IGNORECASE)
# Feed hints arrive as "7h • Edited •" / "7h •" — strip the trailing
# bullet separator and Edited marker before derivation.
_TRAILING_JUNK = re.compile(r"\s*(?:•\s*)?(?:edited\s*)?(?:•\s*)?$", re.IGNORECASE)


def clean_hint(hint):
    if not hint:
        return hint
    h = _LEADING_EDITED.sub("", hint).strip()
    h = _TRAILING_JUNK.sub("", h).strip()
    return h


def norm_comment(c, anchor):
    author = c.get("author") or {}
    author = {
        "name": author.get("name"),
        "profile_url": author.get("profile_url"),
        "headline": author.get("headline"),
    }
    posted_at, approx = approx_posted_at(clean_hint(c.get("posted_at_hint")), anchor)
    replies = [norm_comment(r, anchor) for r in c.get("replies") or []]
    for r in replies:
        r["replies"] = []
    text = c.get("text")
    if not text:
        # Verified image-only comments (no text at all) get the same
        # descriptive placeholder round 1 used, so the archive does not
        # render them as blank.
        text = "(image-only comment)"
    return {
        "comment_id": c.get("comment_id"),
        "author": author,
        "is_author_reply": author.get("profile_url") == OWNER_URL,
        "posted_at": posted_at.isoformat() if posted_at else None,
        "posted_at_hint": c.get("posted_at_hint"),
        "posted_at_approx": True,
        "text": text,
        "likes": c.get("likes") or 0,
        "replies": replies,
    }


def main():
    raw_posts = json.loads(SRC.read_text(encoding="utf-8"), strict=False)
    anchor = parse_iso(SCRAPED_AT)
    written, warnings = 0, []
    total_comments = total_replies = 0
    for p in raw_posts:
        aid = str(p["activity_id"])
        out_path = POSTS_DIR / f"post_{aid}.json"
        if out_path.exists():
            raise SystemExit(f"REFUSING to overwrite existing {out_path}")

        comments = []
        cf = WORK / f"daily_2026-12-03_comments_{aid}.json"
        if cf.exists():
            cdata = json.loads(cf.read_text(encoding="utf-8"))
            comments = [norm_comment(c, anchor) for c in cdata["comments"]]
        n_top = len(comments)
        n_rep = sum(len(c["replies"]) for c in comments)
        total_comments += n_top
        total_replies += n_rep

        comment_count = int(p.get("comment_count") or 0)
        if comment_count != n_top + n_rep:
            warnings.append(
                f"{aid}: comment_count={comment_count} but extracted "
                f"{n_top}+{n_rep}={n_top + n_rep}")

        posted_at, _ = approx_posted_at(clean_hint(p.get("posted_at_hint")), anchor)
        if posted_at is None:
            warnings.append(f"{aid}: could not derive posted_at from "
                            f"hint {p.get('posted_at_hint')!r}")

        post_type = p.get("post_type") or "original"
        if post_type == "article":
            post_type = "article_share"

        post = {
            "activity_id": aid,
            "url": p.get("url") or p.get("canonical_post_url"),
            "author": dict(AUTHOR),
            "posted_at": posted_at.isoformat() if posted_at else None,
            "posted_at_hint": p.get("posted_at_hint"),
            "posted_at_approx": True,
            "text": p.get("text") or p.get("full_text") or "",
            "post_type": post_type,
            "shared_article": p.get("shared_article"),
            "reshared_post": p.get("reshared_post"),
            "likes": int(p.get("likes") or p.get("likes_count") or 0),
            "reposts": int(p.get("reposts") or p.get("reposts_count") or 0),
            "comment_count": comment_count,
            "comments": comments,
            "scraped_at": SCRAPED_AT,
        }
        # Share-keyed post (urn:li:share:... URL): record the share id.
        url = post["url"] or ""
        if ":share:" in url:
            post["share_id"] = aid
        out_path.write_text(
            json.dumps(post, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8")
        written += 1

    print(f"Wrote {written} posts, {total_comments} comments, "
          f"{total_replies} replies.")
    for w in warnings:
        print("WARN:", w)


if __name__ == "__main__":
    main()
