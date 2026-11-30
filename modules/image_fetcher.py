# ============================================================
# Image Fetcher
# Gets relevant royalty-free images from Unsplash API
# Free tier: 50 requests/hour — more than enough
# ============================================================

import requests
import random
from config.settings import UNSPLASH_ACCESS_KEY
from config.trades import TRADES

# Unsplash search terms per trade — returns real contractor photos
TRADE_SEARCH_TERMS = {
    "hvac":               ["hvac technician", "air conditioning repair", "hvac contractor"],
    "plumbing":           ["plumber", "plumbing work", "pipe repair contractor"],
    "electrical":         ["electrician", "electrical work", "electrical contractor"],
    "roofing":            ["roofing contractor", "roofer", "roof installation"],
    "landscaping":        ["landscaping contractor", "lawn care", "landscaping work"],
    "general_contractor": ["construction contractor", "building contractor", "construction site"],
    "painting":           ["painting contractor", "house painter", "painting work"],
    "cleaning":           ["cleaning service", "professional cleaning", "house cleaning"],
}

# Fallback searches if trade-specific ones return nothing
FALLBACK_TERMS = ["contractor working", "field service worker", "small business owner"]


def get_image_for_trade(trade_key):
    """
    Fetch a relevant image URL for a given trade.
    Returns image URL string or None if fetch fails.
    """
    if not UNSPLASH_ACCESS_KEY or UNSPLASH_ACCESS_KEY == "your-unsplash-access-key":
        print("[Images] No Unsplash key configured — skipping featured image")
        return None

    trade    = TRADES.get(trade_key, {})
    searches = TRADE_SEARCH_TERMS.get(trade_key, FALLBACK_TERMS)
    query    = random.choice(searches)

    return fetch_unsplash_image(query)


def fetch_unsplash_image(query):
    """
    Fetch a single image from Unsplash matching the query.
    Returns download URL or None.
    """
    try:
        response = requests.get(
            "https://api.unsplash.com/search/photos",
            params={
                "query":       query,
                "per_page":    10,
                "orientation": "landscape",
                "content_filter": "high",
            },
            headers={
                "Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"
            },
            timeout=15
        )

        if response.status_code != 200:
            print(f"[Images] Unsplash API error: {response.status_code}")
            return None

        data    = response.json()
        results = data.get("results", [])

        if not results:
            print(f"[Images] No results for query: {query}")
            return None

        # Pick a random result from top 5 to vary images
        photo = random.choice(results[:5])

        # Use regular size (1080px wide — good for web)
        image_url = photo["urls"]["regular"]

        # Trigger Unsplash download tracking (required by their API terms)
        track_download(photo["links"]["download_location"])

        print(f"[Images] Found image by {photo['user']['name']} on Unsplash")
        return image_url

    except Exception as e:
        print(f"[Images] Fetch failed: {e}")
        return None


def track_download(download_location):
    """
    Unsplash requires triggering their download endpoint
    when you use an image (part of their API terms of service).
    """
    try:
        requests.get(
            download_location,
            headers={"Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"},
            timeout=10
        )
    except Exception:
        pass  # Non-critical, don't fail the whole post over this
