# FieldAppGuide.org Bot — Setup Guide

## What This Bot Does

Automatically writes and publishes SEO blog posts to your WordPress site.
Covers 8 contractor trades × 8 content types = 64 unique posts before repeating.
Each post auto-injects your affiliate links and Amazon product recommendations.
Posts to WordPress as **drafts** — you do a 5-minute review before publishing live.

---

## Step 1 — Install Python Dependencies

```bash
cd fieldappguide
pip3 install -r requirements.txt
```

---

## Step 2 — Configure your .env file

Copy `.env.example` to `.env` (`cp .env.example .env`) and fill in the values below. Non-secret options (posts per day, schedule, affiliate URLs) stay in `config/settings.py`.

### Anthropic API Key
1. Go to console.anthropic.com
2. Click API Keys → Create Key
3. Paste into `ANTHROPIC_API_KEY`

### WordPress Application Password
1. Log into your WordPress admin
2. Go to Users → Your Profile
3. Scroll to "Application Passwords"
4. Name it "FieldAppGuide Bot" → click Add
5. Copy the password (shown once)
6. Paste into `WP_APP_PASSWORD`
7. Set `WP_URL` to your domain (no trailing slash)
8. Set `WP_USERNAME` to your WP login username

### Unsplash API Key (free)
1. Go to unsplash.com/developers
2. Create a new application (free)
3. Copy your Access Key
4. Paste into `UNSPLASH_ACCESS_KEY`

### Gmail Alert (optional but recommended)
1. Go to myaccount.google.com → Security
2. Enable 2-Step Verification (required for App Passwords)
3. Search "App passwords" → create one for "Mail"
4. Paste the 16-character password into `ALERT_EMAIL_PASSWORD`
5. Set `ALERT_EMAIL_FROM` and `ALERT_EMAIL_TO` to your Gmail address

### Affiliate Links
Update the URLs in `AFFILIATE_LINKS` with your actual affiliate URLs:
- Jobber: get your link from PartnerStack after approval
- Housecall Pro: get your link from PartnerStack after approval
- Others: update when you join those programs

### Amazon Tag
- Set `AMAZON_TAG` to your Amazon Associates tracking ID
- Format is usually: `yoursite-20`

---

## Step 3 — Test All Connections

```bash
python3 bot.py --test
```

All three connections should show ✓ before you run the bot for real.

---

## Step 4 — Run Your First Post

```bash
python3 bot.py --once
```

This publishes ONE post as a draft. Go check it in WordPress admin:
- Does it look right?
- Are the affiliate links there?
- Does it read well?

If yes, you're good to run full batches.

---

## Step 5 — Run a Full Batch

```bash
python3 bot.py
```

This runs `POSTS_PER_DAY` posts (default: 2).

---

## Step 6 — Schedule It (Optional)

To run automatically every day, leave this running:

```bash
python3 bot.py --schedule
```

Or add to Mac cron (runs at 8am daily, no terminal needed):

```bash
crontab -e
```

Add this line (update the path to match where you saved the bot):
```
0 8 * * * cd /Users/yourname/fieldappguide && python3 bot.py >> logs/cron.log 2>&1
```

---

## Daily Workflow (5-10 minutes)

1. Check email for "FieldAppGuide Bot" summary
2. Click each draft link in the email
3. Quick scan: does it look good?
4. Add one personal note if you have one
5. Hit Publish
6. Done

---

## Useful Commands

```bash
python3 bot.py --status    # See how many posts are pending/done
python3 bot.py --once      # Publish exactly one post
python3 bot.py             # Publish POSTS_PER_DAY posts
python3 bot.py --schedule  # Run on daily schedule
python3 bot.py --rebuild   # Reset queue (careful!)
python3 bot.py --test      # Test all connections
```

---

## Affiliate Program Sign-Up Links

- Jobber: https://partnerstack.com (search "Jobber")
- Housecall Pro: https://www.housecallpro.com/paid-affiliates
- Amazon Associates: https://affiliate-program.amazon.com
- Unsplash (free images): https://unsplash.com/developers

---

## Monthly Cost Estimate

| Item | Cost |
|---|---|
| Hosting | ~$3/mo |
| Claude Haiku API (2 posts/day) | ~$0.60/mo |
| Everything else | $0 |
| **Total** | **~$3.60/mo** |

---

## Troubleshooting

**WordPress 401 error:** Check username and application password in your .env file
**WordPress 403 error:** Make sure REST API isn't blocked by a security plugin
**Anthropic error:** Check API key and that your account has credits
**No images:** Check Unsplash access key — posts still publish without images
**Email not sending:** Make sure you're using a Gmail App Password, not your main password

---

## File Structure

```
fieldappguide/
├── bot.py                    ← Run this
├── requirements.txt          ← pip install -r requirements.txt
├── SETUP.md                  ← This file
├── .env.example              ← Copy to .env and add your keys
├── config/
│   ├── settings.py           ← Preferences and affiliate URLs (keys go in .env)
│   └── trades.py             ← Trade configs (software + Amazon products)
├── modules/
│   ├── content_generator.py  ← Claude writing engine
│   ├── wp_publisher.py       ← WordPress REST API integration
│   ├── image_fetcher.py      ← Unsplash free images
│   ├── alerter.py            ← Email summary alerts
│   └── queue_manager.py      ← Post queue and tracking
├── queue/
│   ├── posting_queue.json    ← Auto-generated on first run
│   └── completed_posts.json  ← Log of everything published
└── logs/
    └── bot.log               ← Full activity log
```
