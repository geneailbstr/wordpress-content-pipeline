# ============================================================
# Alert System
# Sends email when posts are published and ready for review
# Uses Gmail SMTP — completely free
# ============================================================

import smtplib
import json
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from config.settings import (
    ALERT_EMAIL_FROM, ALERT_EMAIL_TO, ALERT_EMAIL_PASSWORD
)


def send_daily_summary(published_posts, failed_posts=[]):
    """
    Send a daily email summary of what the bot published.
    Includes links to review each draft in WordPress.
    """
    if not ALERT_EMAIL_PASSWORD or ALERT_EMAIL_PASSWORD == "your-gmail-app-password":
        print("[Alerts] Email not configured — printing summary to console instead")
        print_console_summary(published_posts, failed_posts)
        return

    subject = f"FieldAppGuide Bot — {len(published_posts)} post(s) ready for review"
    body    = build_email_body(published_posts, failed_posts)

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"]    = ALERT_EMAIL_FROM
        msg["To"]      = ALERT_EMAIL_TO

        msg.attach(MIMEText(body, "html"))

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(ALERT_EMAIL_FROM, ALERT_EMAIL_PASSWORD)
            server.sendmail(ALERT_EMAIL_FROM, ALERT_EMAIL_TO, msg.as_string())

        print(f"[Alerts] Email sent to {ALERT_EMAIL_TO}")

    except Exception as e:
        print(f"[Alerts] Email failed: {e}")
        print_console_summary(published_posts, failed_posts)


def build_email_body(published_posts, failed_posts):
    """Build HTML email body."""
    from config.settings import WP_URL

    date_str = datetime.now().strftime("%B %d, %Y")
    wp_admin = f"{WP_URL}/wp-admin/edit.php?post_status=draft&post_type=post"

    rows = ""
    for post in published_posts:
        wp_link  = f"{WP_URL}/wp-admin/post.php?post={post['wp_post_id']}&action=edit"
        rows += f"""
        <tr>
            <td style="padding:8px;border-bottom:1px solid #eee;">
                <a href="{wp_link}" style="color:#0073aa;text-decoration:none;">
                    {post['title']}
                </a>
            </td>
            <td style="padding:8px;border-bottom:1px solid #eee;color:#666;">
                {post['trade'].replace('_',' ').title()}
            </td>
            <td style="padding:8px;border-bottom:1px solid #eee;color:#666;">
                {post['type'].replace('_',' ').title()}
            </td>
        </tr>"""

    failed_section = ""
    if failed_posts:
        failed_section = f"""
        <p style="color:#cc0000;margin-top:20px;">
            ⚠️ {len(failed_posts)} post(s) failed — check logs/bot.log for details.
        </p>"""

    return f"""
    <html><body style="font-family:Arial,sans-serif;max-width:700px;margin:0 auto;padding:20px;">

    <h2 style="color:#333;border-bottom:2px solid #0073aa;padding-bottom:10px;">
        FieldAppGuide.org — Daily Bot Report
    </h2>
    <p style="color:#666;">{date_str}</p>

    <p>{len(published_posts)} draft post(s) are ready for your 5-minute review:</p>

    <table style="width:100%;border-collapse:collapse;margin:20px 0;">
        <thead>
            <tr style="background:#f5f5f5;">
                <th style="padding:10px;text-align:left;">Post Title</th>
                <th style="padding:10px;text-align:left;">Trade</th>
                <th style="padding:10px;text-align:left;">Type</th>
            </tr>
        </thead>
        <tbody>{rows}</tbody>
    </table>

    <p>
        <a href="{wp_admin}"
           style="background:#0073aa;color:white;padding:10px 20px;
                  text-decoration:none;border-radius:4px;display:inline-block;">
            Review All Drafts in WordPress →
        </a>
    </p>

    {failed_section}

    <p style="color:#999;font-size:12px;margin-top:30px;border-top:1px solid #eee;padding-top:15px;">
        Quick review checklist per post:<br>
        ✓ Does the intro hook feel specific and real?<br>
        ✓ Is the pricing information current?<br>
        ✓ Does the verdict take a clear position?<br>
        ✓ Add one personal experience line if possible<br>
        ✓ Hit Publish
    </p>

    </body></html>
    """


def print_console_summary(published_posts, failed_posts):
    """Print summary to console if email isn't configured."""
    print("\n" + "="*60)
    print("FIELDAPPGUIDE BOT — DAILY SUMMARY")
    print("="*60)
    print(f"Date: {datetime.now().strftime('%B %d, %Y %H:%M')}")
    print(f"Published to draft: {len(published_posts)} post(s)")

    for post in published_posts:
        print(f"\n  ✓ {post['title']}")
        print(f"    Trade: {post['trade']}")
        print(f"    WP Post ID: {post['wp_post_id']}")

    if failed_posts:
        print(f"\n  ✗ {len(failed_posts)} post(s) failed — check logs/bot.log")

    print("\n" + "="*60 + "\n")
