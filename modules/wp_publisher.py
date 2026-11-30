# ============================================================
# WordPress Publisher
# Posts content to WordPress via REST API
# Uses Application Password auth (no plugin needed)
# ============================================================

import requests
import base64
import json
from datetime import datetime
from config.settings import (
    WP_URL, WP_USERNAME, WP_APP_PASSWORD,
    PUBLISH_STATUS, AUTHOR_ID
)
from config.trades import TRADES


def get_auth_header():
    """Build Basic Auth header from WP credentials."""
    credentials = f"{WP_USERNAME}:{WP_APP_PASSWORD}"
    token = base64.b64encode(credentials.encode()).decode("utf-8")
    return {"Authorization": f"Basic {token}"}


def get_or_create_category(trade_key):
    """
    Get WordPress category ID for a trade, creating it if needed.
    Returns category ID.
    """
    trade     = TRADES[trade_key]
    cat_name  = trade["label"]
    api_url   = f"{WP_URL}/wp-json/wp/v2/categories"
    headers   = get_auth_header()

    # Check if category already exists
    response = requests.get(
        api_url,
        params={"search": cat_name, "per_page": 10},
        headers=headers,
        timeout=30
    )

    if response.status_code == 200:
        categories = response.json()
        for cat in categories:
            if cat["name"].lower() == cat_name.lower():
                return cat["id"]

    # Create new category
    response = requests.post(
        api_url,
        headers={**headers, "Content-Type": "application/json"},
        json={"name": cat_name, "slug": trade_key.replace("_", "-")},
        timeout=30
    )

    if response.status_code == 201:
        cat_id = response.json()["id"]
        print(f"[WordPress] Created category: {cat_name} (ID: {cat_id})")
        return cat_id

    print(f"[WordPress] Warning: Could not create category {cat_name}")
    return 1  # Fall back to default category


def get_or_create_tags(content_type, trade_key):
    """Create/get tags for the post. Returns list of tag IDs."""
    trade    = TRADES[trade_key]
    tag_names = [
        trade["label"].lower(),
        "field service software",
        "contractor apps",
        content_type.replace("_", " "),
        "small business software",
    ]

    api_url = f"{WP_URL}/wp-json/wp/v2/tags"
    headers = get_auth_header()
    tag_ids = []

    for tag_name in tag_names:
        # Check if tag exists
        response = requests.get(
            api_url,
            params={"search": tag_name, "per_page": 5},
            headers=headers,
            timeout=15
        )

        if response.status_code == 200:
            tags = response.json()
            found = False
            for tag in tags:
                if tag["name"].lower() == tag_name.lower():
                    tag_ids.append(tag["id"])
                    found = True
                    break

            if not found:
                # Create tag
                create_resp = requests.post(
                    api_url,
                    headers={**headers, "Content-Type": "application/json"},
                    json={"name": tag_name},
                    timeout=15
                )
                if create_resp.status_code == 201:
                    tag_ids.append(create_resp.json()["id"])

    return tag_ids


def set_featured_image(post_id, image_url, title):
    """
    Download image from Unsplash and set as featured image.
    Returns media ID or None.
    """
    try:
        # Download image
        img_response = requests.get(image_url, timeout=30)
        if img_response.status_code != 200:
            return None

        # Upload to WordPress media library
        media_url = f"{WP_URL}/wp-json/wp/v2/media"
        headers   = get_auth_header()
        filename  = f"{title[:50].lower().replace(' ', '-')}.jpg"

        media_response = requests.post(
            media_url,
            headers={
                **headers,
                "Content-Disposition": f'attachment; filename="{filename}"',
                "Content-Type": "image/jpeg",
            },
            data=img_response.content,
            timeout=60
        )

        if media_response.status_code == 201:
            media_id = media_response.json()["id"]
            print(f"[WordPress] Featured image uploaded (ID: {media_id})")
            return media_id

    except Exception as e:
        print(f"[WordPress] Image upload failed: {e}")

    return None


def publish_post(post_data, image_url=None):
    """
    Publish a post to WordPress.
    Returns (success: bool, post_id: int, post_url: str)
    """
    api_url = f"{WP_URL}/wp-json/wp/v2/posts"
    headers = {**get_auth_header(), "Content-Type": "application/json"}

    # Get category and tags
    category_id = get_or_create_category(post_data["trade"])
    tag_ids     = get_or_create_tags(post_data["type"], post_data["trade"])

    # Build post payload
    payload = {
        "title":      post_data["title"],
        "content":    post_data["content"],
        "excerpt":    post_data["excerpt"],
        "status":     PUBLISH_STATUS,
        "author":     AUTHOR_ID,
        "categories": [category_id],
        "tags":       tag_ids,
        "meta": {
            "rank_math_description": post_data["excerpt"][:160],
        }
    }

    # Try to publish
    print(f"[WordPress] Publishing: {post_data['title']}")
    response = requests.post(
        api_url,
        headers=headers,
        json=payload,
        timeout=60
    )

    if response.status_code in (200, 201):
        result   = response.json()
        post_id  = result["id"]
        post_url = result["link"]

        # Set featured image if we have one
        if image_url:
            media_id = set_featured_image(post_id, image_url, post_data["title"])
            if media_id:
                # Update post with featured image
                requests.post(
                    f"{api_url}/{post_id}",
                    headers=headers,
                    json={"featured_media": media_id},
                    timeout=30
                )

        print(f"[WordPress] SUCCESS: Post ID {post_id} — {post_url}")
        return True, post_id, post_url

    else:
        error = response.text
        print(f"[WordPress] FAILED: {response.status_code} — {error}")
        return False, None, None


def verify_connection():
    """Test WordPress API connection before running the bot."""
    try:
        response = requests.get(
            f"{WP_URL}/wp-json/wp/v2/posts",
            headers=get_auth_header(),
            params={"per_page": 1},
            timeout=15
        )
        if response.status_code == 200:
            print("[WordPress] Connection verified ✓")
            return True
        else:
            print(f"[WordPress] Connection failed: {response.status_code}")
            print("Check your WP_URL, WP_USERNAME, and WP_APP_PASSWORD in your .env file")
            return False
    except Exception as e:
        print(f"[WordPress] Connection error: {e}")
        return False
