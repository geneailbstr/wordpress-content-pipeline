# ============================================================
# FieldAppGuide.org — Configuration
# Secrets (API keys, passwords) are read from a .env file — never commit it.
# Copy .env.example to .env and fill it in.
# ============================================================

import os
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

# --- Anthropic API ---
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL   = "claude-haiku-4-5"   # cheapest, plenty good for this

# --- WordPress ---
WP_URL      = os.getenv("WP_URL", "https://example.com")   # your domain, no trailing slash
WP_USERNAME = os.getenv("WP_USERNAME", "")
WP_APP_PASSWORD = os.getenv("WP_APP_PASSWORD", "")     # WordPress Application Password

# --- Unsplash (free images) ---
UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY", "")  # free at unsplash.com/developers

# --- Alert email (uses Gmail SMTP — free) ---
ALERT_EMAIL_FROM     = os.getenv("ALERT_EMAIL_FROM", "")
ALERT_EMAIL_TO       = os.getenv("ALERT_EMAIL_TO", "")
ALERT_EMAIL_PASSWORD = os.getenv("ALERT_EMAIL_PASSWORD", "")  # Gmail App Password (not main password)

# --- Posting schedule ---
POSTS_PER_DAY = 2          # start conservative, raise once you trust the output
POST_HOUR     = 8          # publish drafts at 8am daily
POST_MINUTE   = 0

# --- Content settings ---
PUBLISH_STATUS  = "draft"   # KEEP AS DRAFT until you trust output — then switch to "publish"
MIN_WORD_COUNT  = 1500
MAX_WORD_COUNT  = 2500
AUTHOR_ID       = 1         # WordPress user ID (1 = first admin account)

# --- Amazon affiliate tag ---
AMAZON_TAG = os.getenv("AMAZON_TAG", "")   # your Amazon Associates tag

# --- Affiliate links ---
# These get auto-injected based on which trade the post is about
AFFILIATE_LINKS = {
    "jobber": {
        "url": "https://go.getjobber.com/YOUR_AFFILIATE_ID",
        "name": "Jobber",
        "trial_text": "Start your free 14-day trial"
    },
    "housecall_pro": {
        "url": "https://www.housecallpro.com/YOUR_AFFILIATE_ID",
        "name": "Housecall Pro",
        "trial_text": "Try Housecall Pro free"
    },
    "fieldpulse": {
        "url": "https://fieldpulse.com/?ref=YOUR_REF",
        "name": "FieldPulse",
        "trial_text": "Start free with FieldPulse"
    },
    "workyard": {
        "url": "https://www.workyard.com/?ref=YOUR_REF",
        "name": "Workyard",
        "trial_text": "Try Workyard free"
    },
    "jobnimbus": {
        "url": "https://www.jobnimbus.com/?ref=YOUR_REF",
        "name": "JobNimbus",
        "trial_text": "Start free with JobNimbus"
    },
}

# --- Author bio (appears in every post — your E-E-A-T signal) ---
AUTHOR_BIO = """
<em>Reviewed by Eugene Silva-Davis, founder of FieldAppGuide.org.
Eugene spent over a decade in field operations — pipeline services,
oilfield work, and heavy equipment — before transitioning into tech.
He built this site because he knows firsthand what software actually
works when you're running a crew, not just demoing from a boardroom.</em>
"""

# --- FTC Disclosure (required — appears on every post) ---
FTC_DISCLOSURE = """
<strong>Disclosure:</strong> FieldAppGuide.org is reader-supported.
When you purchase through links on this site, we may earn an affiliate
commission at no extra cost to you. As an Amazon Associate we earn from
qualifying purchases. We only recommend software and products we believe
are genuinely useful for trade business owners.
"""
