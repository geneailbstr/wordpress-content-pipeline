# ============================================================
# Content Generator
# Uses Claude Haiku to write full SEO blog posts
# Each post includes: pricing data, comparison tables,
# decision framework, real user sentiment context,
# affiliate links, Amazon products, author bio, FTC disclosure
# ============================================================

import anthropic
import json
from config.settings import (
    ANTHROPIC_API_KEY, ANTHROPIC_MODEL,
    AFFILIATE_LINKS, AMAZON_TAG, AUTHOR_BIO, FTC_DISCLOSURE,
    MIN_WORD_COUNT, MAX_WORD_COUNT
)
from config.trades import TRADES

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


# -------------------------------------------------------
# Prompt builders — one per content type
# -------------------------------------------------------

def build_prompt(trade_key, content_type):
    """
    Route to the right prompt builder based on content type.
    Returns (system_prompt, user_prompt, suggested_title)
    """
    trade = TRADES[trade_key]
    builders = {
        "best_software":  prompt_best_software,
        "comparison":     prompt_comparison,
        "review":         prompt_review,
        "pain_point":     prompt_pain_point,
        "tech_setup":     prompt_tech_setup,
        "free_tools":     prompt_free_tools,
        "how_to":         prompt_how_to,
        "buyer_guide":    prompt_buyer_guide,
    }
    builder = builders.get(content_type, prompt_best_software)
    return builder(trade_key, trade)


def get_software_context(trade_key):
    """Build software context string for prompts."""
    trade = TRADES[trade_key]
    software_list = trade["software"]
    lines = []
    for sw in software_list:
        if sw in AFFILIATE_LINKS:
            info = AFFILIATE_LINKS[sw]
            lines.append(f"- {info['name']}: affiliate link available")
    return "\n".join(lines)


def get_amazon_context(trade_key):
    """Build Amazon product list for prompts."""
    trade = TRADES[trade_key]
    products = trade["amazon_products"]
    lines = [f"- {p['name']}" for p in products]
    return "\n".join(lines)


def get_pain_points(trade_key):
    trade = TRADES[trade_key]
    return "\n".join([f"- {p}" for p in trade["pain_points"]])


# -------------------------------------------------------
# Individual prompt builders
# -------------------------------------------------------

def prompt_best_software(trade_key, trade):
    title = f"Best Software for {trade['full_name']} in 2026"
    system = """You are an expert content writer for FieldAppGuide.org,
a software review site for trade contractors written by a former field
operations professional with 10+ years in pipeline and oilfield work.

Write authoritative, honest, helpful content. Take clear positions.
Recommend specific products with reasons. Write like a knowledgeable
peer talking to a contractor, not a marketer talking at one.

IMPORTANT RULES:
- Always recommend one clear winner at the top
- Include a quick verdict box early in the post
- Use specific pricing (look up realistic current pricing)
- Include a scored comparison table
- Write a "Who should choose X" decision framework
- Reference real user feedback themes from review sites
- End with strong CTAs to affiliate links
- Word count: 1,500-2,000 words
- Format: HTML (will be pasted into WordPress)"""

    user = f"""Write a complete HTML blog post titled: "{title}"

Trade: {trade['full_name']}
Common pain points:
{get_pain_points(trade_key)}

Software to review:
{get_software_context(trade_key)}

Amazon products to recommend in a "gear" section:
{get_amazon_context(trade_key)}

Structure the post as:
1. <h1> title
2. Quick verdict box (styled div) — clear winner stated upfront
3. Why {trade['full_name']} need dedicated software
4. Comparison table (features, pricing, best for)
5. Individual software reviews (pros, cons, pricing, best use case)
6. Decision framework: "Choose X if..." for each option
7. What real users say (reference common themes from reviews)
8. Gear section: "Best tech to run your software in the field" with Amazon products
9. Final verdict and recommendation
10. Two CTA buttons (primary + secondary affiliate link)

Use placeholder affiliate links like: AFFILIATE_LINK_JOBBER, AFFILIATE_LINK_HOUSECALL_PRO etc.
Use placeholder Amazon links like: AMAZON_LINK_1, AMAZON_LINK_2 etc.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER at appropriate spots.

Write in HTML. Make it comprehensive and genuinely helpful."""

    return system, user, title


def prompt_comparison(trade_key, trade):
    software_keys = trade["software"][:2]
    sw_names = []
    for sw in software_keys:
        if sw in AFFILIATE_LINKS:
            sw_names.append(AFFILIATE_LINKS[sw]["name"])

    if len(sw_names) < 2:
        sw_names = ["Jobber", "Housecall Pro"]

    title = f"{sw_names[0]} vs {sw_names[1]} for {trade['full_name']}: Honest Comparison (2026)"

    system = """You are an expert reviewer for FieldAppGuide.org.
Write brutally honest, specific comparisons that help contractors
make real purchasing decisions. Take a clear position at the end.
Don't sit on the fence. Your reader needs to decide today.
Format: HTML. Length: 1,500-2,000 words."""

    user = f"""Write a complete HTML blog post: "{title}"

This is a head-to-head comparison for {trade['full_name']}.

Pain points this software solves:
{get_pain_points(trade_key)}

Amazon gear section products:
{get_amazon_context(trade_key)}

Structure:
1. <h1> title
2. TL;DR box — who wins and why in 2 sentences
3. Side-by-side pricing table (current realistic pricing)
4. Feature-by-feature comparison (scheduling, invoicing, mobile app,
   customer comms, reporting, integrations, customer support)
5. Where {sw_names[0]} wins
6. Where {sw_names[1]} wins
7. Who should choose {sw_names[0]} (specific scenarios)
8. Who should choose {sw_names[1]} (specific scenarios)
9. What {trade['label']} contractors say (common review themes)
10. Final verdict — pick one winner for most {trade['label']} businesses
11. Gear section with Amazon products
12. CTA buttons

Use AFFILIATE_LINK_JOBBER, AFFILIATE_LINK_HOUSECALL_PRO etc. as placeholders.
Use AMAZON_LINK_1, AMAZON_LINK_2 etc. for Amazon.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER."""

    return system, user, title


def prompt_review(trade_key, trade):
    primary = trade["primary_software"]
    sw_name = AFFILIATE_LINKS.get(primary, {}).get("name", "Jobber")
    title = f"{sw_name} Review 2026: Is It Worth It for {trade['full_name']}?"

    system = """You are a hands-on reviewer for FieldAppGuide.org writing
for trade contractors who don't have time for fluff. Be specific,
honest, and direct. If something is overpriced or weak, say so.
Format: HTML. Length: 1,500-2,000 words."""

    user = f"""Write a complete HTML review post: "{title}"

Audience: {trade['full_name']} evaluating {sw_name}

Pain points they're trying to solve:
{get_pain_points(trade_key)}

Amazon gear section:
{get_amazon_context(trade_key)}

Structure:
1. <h1> title
2. Quick verdict box (rating out of 5, one-line summary)
3. Who {sw_name} is best for
4. Pricing breakdown (all tiers, what you actually get)
5. Feature deep-dive (what works well, what's lacking)
6. Mobile app experience (critical for field workers)
7. Setup and learning curve — honest take
8. Customer support quality
9. What {trade['label']} contractors say (review themes from G2/Capterra)
10. Pros and cons table
11. Alternatives worth considering
12. Final verdict with star rating
13. Gear section
14. CTA

Use AFFILIATE_LINK_{primary.upper()} etc. as placeholders.
Use AMAZON_LINK_1, AMAZON_LINK_2 etc.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER."""

    return system, user, title


def prompt_pain_point(trade_key, trade):
    pain = trade["pain_points"][0]
    title = f"How to Stop {pain.capitalize()} as a {trade['label']} Contractor"

    system = """You are writing practical, experience-based advice for
FieldAppGuide.org. Your reader is a contractor with a real problem.
Solve it. Then show how the right software makes it permanent.
Format: HTML. Length: 1,200-1,800 words."""

    user = f"""Write a complete HTML post: "How to Stop {pain.capitalize()} as a {trade['label']} Contractor"

This post starts with the problem, gives practical non-software fixes,
then naturally leads into how the right software (with affiliate links)
solves it permanently.

Software solutions:
{get_software_context(trade_key)}

Amazon gear section:
{get_amazon_context(trade_key)}

Structure:
1. <h1> title
2. Open with a relatable scenario — a {trade['label']} contractor
   dealing with this exact problem at the end of a long day
3. Why this problem happens (root causes)
4. 3-4 practical fixes you can do today (no software needed)
5. Why software solves it permanently
6. Software recommendations with links
7. Gear section
8. Conclusion

Use AFFILIATE_LINK_JOBBER etc. as placeholders.
Use AMAZON_LINK_1, AMAZON_LINK_2 etc.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER."""

    return system, user, title


def prompt_tech_setup(trade_key, trade):
    title = f"Best Tech Setup for {trade['full_name']} in 2026 (Complete Toolkit)"

    system = """You are writing a practical gear + software guide for
FieldAppGuide.org. This post is Amazon-heavy with affiliate software links
woven in naturally. Be specific with product recommendations.
Format: HTML. Length: 1,500-2,000 words."""

    user = f"""Write a complete HTML post: "{title}"

This post covers the complete tech toolkit a {trade['label']} contractor
needs — devices, accessories, and software — to run a modern, efficient business.

Software to recommend:
{get_software_context(trade_key)}

Amazon products (be specific, recommend actual products):
{get_amazon_context(trade_key)}

Structure:
1. <h1> title
2. Intro — why the right tech stack matters for {trade['label']} contractors
3. The core device: what tablet/phone to run on
4. Essential accessories (truck mount, case, keyboard, power bank)
5. Connectivity: staying online in the field
6. The right software (affiliate links)
7. Diagnostic/specialty tools for {trade['label']} work
8. Consumables every {trade['label']} truck needs
9. Total cost of the full setup
10. CTA

Use AFFILIATE_LINK_JOBBER etc. and AMAZON_LINK_1, AMAZON_LINK_2 etc.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER."""

    return system, user, title


def prompt_free_tools(trade_key, trade):
    title = f"Best Free Tools for Solo {trade['full_name']} Just Starting Out (2026)"

    system = """You are writing a genuinely helpful guide for new solo
contractors at FieldAppGuide.org. Be honest about free tool limitations.
Lead them toward paid tools naturally when they're ready.
Format: HTML. Length: 1,200-1,800 words."""

    user = f"""Write a complete HTML post: "{title}"

Audience: Solo {trade['label']} contractors just starting out, budget-conscious,
not sure if they need paid software yet.

Software (include free trials and free tiers):
{get_software_context(trade_key)}

Amazon gear (budget-friendly picks):
{get_amazon_context(trade_key)}

Structure:
1. <h1> title
2. What you actually need when starting out (vs what you think you need)
3. Free tools that work: invoicing, scheduling, communication
4. When free tools stop being enough (clear signals to watch for)
5. Best paid options when you're ready to upgrade (affiliate links)
6. Gear that won't break the bank
7. Action plan: get set up in one afternoon
8. CTA

Use AFFILIATE_LINK_JOBBER etc. and AMAZON_LINK_1, AMAZON_LINK_2 etc.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER."""

    return system, user, title


def prompt_how_to(trade_key, trade):
    pain = trade["pain_points"][1] if len(trade["pain_points"]) > 1 else trade["pain_points"][0]
    title = f"How to {pain.capitalize()} as a {trade['label']} Contractor (Step by Step)"

    system = """You are writing a step-by-step practical guide for
FieldAppGuide.org. Be specific. Use numbered steps. Include screenshots
description placeholders. Lead naturally to software recommendations.
Format: HTML. Length: 1,200-1,800 words."""

    user = f"""Write a complete HTML how-to post: "{title}"

Audience: {trade['full_name']} who struggle with {pain}

Software solutions:
{get_software_context(trade_key)}

Amazon gear:
{get_amazon_context(trade_key)}

Structure:
1. <h1> title
2. Why this matters (cost of getting it wrong)
3. Step-by-step process (numbered, specific)
4. Common mistakes to avoid
5. How software makes this easier (affiliate links)
6. Gear that helps
7. Quick recap checklist
8. CTA

Use AFFILIATE_LINK_JOBBER etc. and AMAZON_LINK_1, AMAZON_LINK_2 etc.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER."""

    return system, user, title


def prompt_buyer_guide(trade_key, trade):
    title = f"Complete Software Buyer's Guide for {trade['full_name']} (2026)"

    system = """You are writing a comprehensive buyer's guide for
FieldAppGuide.org that ranks for broad informational keywords and
funnels readers into more specific comparison posts and affiliate links.
This is a pillar/cornerstone piece. Be thorough.
Format: HTML. Length: 2,000-2,500 words."""

    user = f"""Write a complete HTML buyer's guide: "{title}"

Audience: {trade['full_name']} researching software for the first time
or looking to switch from their current solution.

Software to cover:
{get_software_context(trade_key)}

Amazon gear section:
{get_amazon_context(trade_key)}

Structure:
1. <h1> title
2. Do you actually need software? (honest answer)
3. What {trade['label']} software actually does (features explained simply)
4. What to look for: 7 key criteria with explanations
5. Pricing guide: what to expect at each budget level
6. Top picks with mini-reviews and affiliate links
7. Red flags: what to avoid
8. How to switch from paper/spreadsheets
9. Implementation tips: getting your crew to actually use it
10. Gear section
11. FAQ
12. Final recommendation
13. CTA

Use AFFILIATE_LINK_JOBBER etc. and AMAZON_LINK_1, AMAZON_LINK_2 etc.
Include AUTHOR_BIO_PLACEHOLDER and FTC_DISCLOSURE_PLACEHOLDER."""

    return system, user, title


# -------------------------------------------------------
# Main generator function
# -------------------------------------------------------

def generate_post(trade_key, content_type):
    """
    Generate a complete blog post for a given trade and content type.
    Returns dict with title, content, excerpt.
    """
    print(f"[Generator] Writing {content_type} post for {trade_key}...")

    system_prompt, user_prompt, suggested_title = build_prompt(trade_key, content_type)

    message = client.messages.create(
        model=ANTHROPIC_MODEL,
        max_tokens=4096,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}]
    )

    raw_content = message.content[0].text

    # Inject real affiliate links + author bio + disclosure
    content = inject_links(raw_content, trade_key)

    # Extract title from H1 if present
    title = extract_title(content) or suggested_title

    # Build excerpt
    excerpt = build_excerpt(content)

    print(f"[Generator] Done: '{title}' ({count_words(content)} words)")

    return {
        "title":   title,
        "content": content,
        "excerpt": excerpt,
        "trade":   trade_key,
        "type":    content_type,
    }


def inject_links(content, trade_key):
    """Replace placeholder links with real affiliate links."""
    trade = TRADES[trade_key]

    # Software affiliate links
    for sw_key, sw_data in AFFILIATE_LINKS.items():
        placeholder = f"AFFILIATE_LINK_{sw_key.upper()}"
        real_url    = sw_data["url"]
        link_html   = f'<a href="{real_url}" target="_blank" rel="nofollow sponsored">{sw_data["name"]}</a>'
        content = content.replace(placeholder, link_html)

    # Amazon product links
    products = trade["amazon_products"]
    for i, product in enumerate(products, 1):
        placeholder  = f"AMAZON_LINK_{i}"
        search_query = product["search"].replace(" ", "+")
        amazon_url   = f"https://www.amazon.com/s?k={search_query}&tag={AMAZON_TAG}"
        link_html    = f'<a href="{amazon_url}" target="_blank" rel="nofollow sponsored">{product["name"]}</a>'
        content = content.replace(placeholder, link_html)

    # Author bio and disclosure
    content = content.replace("AUTHOR_BIO_PLACEHOLDER", AUTHOR_BIO)
    content = content.replace("FTC_DISCLOSURE_PLACEHOLDER", FTC_DISCLOSURE)

    return content


def extract_title(content):
    """Pull title from first H1 tag."""
    import re
    match = re.search(r'<h1[^>]*>(.*?)</h1>', content, re.IGNORECASE | re.DOTALL)
    if match:
        # Strip any HTML tags inside h1
        title = re.sub(r'<[^>]+>', '', match.group(1))
        return title.strip()
    return None


def build_excerpt(content):
    """Build a clean 160-character excerpt from content."""
    import re
    # Strip HTML tags
    text = re.sub(r'<[^>]+>', ' ', content)
    # Collapse whitespace
    text = ' '.join(text.split())
    return text[:157] + "..." if len(text) > 160 else text


def count_words(content):
    import re
    text = re.sub(r'<[^>]+>', ' ', content)
    return len(text.split())
