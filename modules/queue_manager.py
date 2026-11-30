# ============================================================
# Queue Manager
# Builds the posting queue from trades + content types
# Tracks what's been published so nothing repeats
# ============================================================

import json
import os
import random
from datetime import datetime
from config.trades import TRADES, CONTENT_TYPES

QUEUE_FILE  = "queue/posting_queue.json"
DONE_FILE   = "queue/completed_posts.json"

# -------------------------------------------------------
# Queue building
# -------------------------------------------------------

def build_queue():
    """
    Generates the full posting queue by combining every trade
    with every content type. Shuffles so posts aren't predictable.
    """
    queue = []

    for trade_key, trade_data in TRADES.items():
        for content_type in CONTENT_TYPES:
            entry = {
                "trade":        trade_key,
                "content_type": content_type,
                "status":       "pending",
                "created_at":   datetime.now().isoformat(),
                "published_at": None,
                "wp_post_id":   None,
                "title":        None,
            }
            queue.append(entry)

    random.shuffle(queue)

    os.makedirs("queue", exist_ok=True)
    with open(QUEUE_FILE, "w") as f:
        json.dump(queue, f, indent=2)

    print(f"[Queue] Built {len(queue)} posts in queue")
    return queue


def load_queue():
    """Load queue from disk, build it fresh if it doesn't exist."""
    if not os.path.exists(QUEUE_FILE):
        return build_queue()

    with open(QUEUE_FILE, "r") as f:
        return json.load(f)


def get_next_pending(queue):
    """Return the next pending item from the queue."""
    for item in queue:
        if item["status"] == "pending":
            return item
    return None


def mark_complete(queue, trade, content_type, wp_post_id, title):
    """Mark a queue item as completed after successful publish."""
    for item in queue:
        if item["trade"] == trade and item["content_type"] == content_type:
            item["status"]       = "completed"
            item["published_at"] = datetime.now().isoformat()
            item["wp_post_id"]   = wp_post_id
            item["title"]        = title
            break

    save_queue(queue)
    log_completed(trade, content_type, wp_post_id, title)


def mark_failed(queue, trade, content_type, error):
    """Mark a queue item as failed so we can retry later."""
    for item in queue:
        if item["trade"] == trade and item["content_type"] == content_type:
            item["status"] = "failed"
            item["error"]  = str(error)
            break

    save_queue(queue)


def save_queue(queue):
    with open(QUEUE_FILE, "w") as f:
        json.dump(queue, f, indent=2)


def log_completed(trade, content_type, wp_post_id, title):
    """Append to completed log for easy review."""
    os.makedirs("queue", exist_ok=True)
    log = []

    if os.path.exists(DONE_FILE):
        with open(DONE_FILE, "r") as f:
            log = json.load(f)

    log.append({
        "trade":        trade,
        "content_type": content_type,
        "wp_post_id":   wp_post_id,
        "title":        title,
        "published_at": datetime.now().isoformat(),
    })

    with open(DONE_FILE, "w") as f:
        json.dump(log, f, indent=2)


def queue_stats(queue):
    """Print a quick status summary."""
    pending   = sum(1 for i in queue if i["status"] == "pending")
    completed = sum(1 for i in queue if i["status"] == "completed")
    failed    = sum(1 for i in queue if i["status"] == "failed")
    total     = len(queue)

    print(f"\n[Queue Stats]")
    print(f"  Total:     {total}")
    print(f"  Pending:   {pending}")
    print(f"  Completed: {completed}")
    print(f"  Failed:    {failed}")
    print(f"  Progress:  {round(completed/total*100, 1)}%\n")
