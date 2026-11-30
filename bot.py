#!/usr/bin/env python3
# ============================================================
# FieldAppGuide.org — Main Bot
#
# Usage:
#   python bot.py            — run one batch (POSTS_PER_DAY posts)
#   python bot.py --once     — publish exactly one post
#   python bot.py --schedule — run on schedule (leave terminal open)
#   python bot.py --status   — show queue stats
#   python bot.py --rebuild  — rebuild queue from scratch
#   python bot.py --test     — test all connections without publishing
#
# ============================================================

import sys
import os
import time
import logging
import schedule
from datetime import datetime

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.settings import POSTS_PER_DAY, POST_HOUR, POST_MINUTE
from modules.queue_manager  import (load_queue, get_next_pending,
                                     mark_complete, mark_failed,
                                     build_queue, queue_stats)
from modules.content_generator import generate_post
from modules.wp_publisher      import publish_post, verify_connection
from modules.image_fetcher     import get_image_for_trade
from modules.alerter           import send_daily_summary, print_console_summary

# -------------------------------------------------------
# Logging
# -------------------------------------------------------

os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("logs/bot.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
log = logging.getLogger(__name__)


# -------------------------------------------------------
# Core run function
# -------------------------------------------------------

def run_batch(count=None):
    """
    Run one batch of posts.
    count overrides POSTS_PER_DAY if provided.
    """
    posts_to_run    = count or POSTS_PER_DAY
    published_posts = []
    failed_posts    = []

    log.info(f"=== Bot starting — publishing {posts_to_run} post(s) ===")

    # Load queue
    queue = load_queue()

    for i in range(posts_to_run):
        item = get_next_pending(queue)

        if not item:
            log.info("Queue empty — all posts have been published!")
            break

        trade_key    = item["trade"]
        content_type = item["content_type"]

        log.info(f"[{i+1}/{posts_to_run}] {trade_key} / {content_type}")

        try:
            # 1. Generate content
            post_data = generate_post(trade_key, content_type)

            # 2. Fetch featured image
            image_url = get_image_for_trade(trade_key)

            # 3. Publish to WordPress
            success, wp_post_id, wp_url = publish_post(post_data, image_url)

            if success:
                mark_complete(queue, trade_key, content_type, wp_post_id, post_data["title"])
                published_posts.append({
                    "title":      post_data["title"],
                    "trade":      trade_key,
                    "type":       content_type,
                    "wp_post_id": wp_post_id,
                    "url":        wp_url,
                })
                log.info(f"✓ Published: {post_data['title']}")
            else:
                mark_failed(queue, trade_key, content_type, "WordPress publish failed")
                failed_posts.append(item)
                log.error(f"✗ Failed: {trade_key}/{content_type}")

        except Exception as e:
            mark_failed(queue, trade_key, content_type, str(e))
            failed_posts.append(item)
            log.error(f"✗ Error on {trade_key}/{content_type}: {e}", exc_info=True)

        # Brief pause between posts to be kind to APIs
        if i < posts_to_run - 1:
            time.sleep(5)

    # Send summary alert
    if published_posts or failed_posts:
        send_daily_summary(published_posts, failed_posts)

    log.info(f"=== Batch complete: {len(published_posts)} published, {len(failed_posts)} failed ===")
    return published_posts, failed_posts


def test_connections():
    """Test all API connections without publishing anything."""
    print("\n[Test] Checking all connections...\n")

    # WordPress
    wp_ok = verify_connection()

    # Anthropic
    try:
        import anthropic
        from config.settings import ANTHROPIC_API_KEY, ANTHROPIC_MODEL
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        msg = client.messages.create(
            model=ANTHROPIC_MODEL,
            max_tokens=10,
            messages=[{"role": "user", "content": "Say OK"}]
        )
        print("[Anthropic] Connection verified ✓")
        anthropic_ok = True
    except Exception as e:
        print(f"[Anthropic] Connection failed: {e}")
        anthropic_ok = False

    # Unsplash
    try:
        from modules.image_fetcher import fetch_unsplash_image
        url = fetch_unsplash_image("contractor")
        if url:
            print("[Unsplash] Connection verified ✓")
            unsplash_ok = True
        else:
            print("[Unsplash] No results — check API key")
            unsplash_ok = False
    except Exception as e:
        print(f"[Unsplash] Connection failed: {e}")
        unsplash_ok = False

    print(f"\n{'='*40}")
    print(f"WordPress:  {'✓ OK' if wp_ok else '✗ FAIL'}")
    print(f"Anthropic:  {'✓ OK' if anthropic_ok else '✗ FAIL'}")
    print(f"Unsplash:   {'✓ OK' if unsplash_ok else '✗ FAIL (optional)'}")
    print(f"{'='*40}\n")

    all_critical = wp_ok and anthropic_ok
    if all_critical:
        print("All critical connections working — ready to run!\n")
    else:
        print("Fix the failed connections before running the bot.\n")

    return all_critical


# -------------------------------------------------------
# Scheduler
# -------------------------------------------------------

def run_scheduled():
    """Run bot on a daily schedule. Keep terminal open."""
    log.info(f"Scheduler started — will run daily at {POST_HOUR:02d}:{POST_MINUTE:02d}")
    log.info("Press Ctrl+C to stop")

    schedule.every().day.at(f"{POST_HOUR:02d}:{POST_MINUTE:02d}").do(run_batch)

    # Run immediately on start too
    run_batch()

    while True:
        schedule.run_pending()
        time.sleep(60)


# -------------------------------------------------------
# Entry point
# -------------------------------------------------------

if __name__ == "__main__":
    args = sys.argv[1:]

    if "--test" in args:
        test_connections()

    elif "--status" in args:
        queue = load_queue()
        queue_stats(queue)

    elif "--rebuild" in args:
        confirm = input("Rebuild queue? This resets all pending items. (yes/no): ")
        if confirm.lower() == "yes":
            build_queue()
            print("Queue rebuilt.")
        else:
            print("Cancelled.")

    elif "--schedule" in args:
        run_scheduled()

    elif "--once" in args:
        run_batch(count=1)

    else:
        # Default: run one batch
        run_batch()
