# WordPress Content Pipeline

A Python automation that writes, illustrates and publishes blog posts to a WordPress site on a daily schedule, with a human review step before anything goes live.

I built it to run FieldAppGuide.org (launching soon), a site that reviews business software for trade contractors (HVAC, plumbing, electrical, roofing and more). I spent over ten years in pipeline and oilfield field operations, so the site covers software I know crews actually need.

## How it works

```mermaid
flowchart LR
    Q[Post queue<br/>8 trades x 8 post types] --> G[Content generator<br/>Anthropic API]
    G --> L[Link + disclosure<br/>injection]
    I[Image fetcher<br/>Unsplash API] --> P
    L --> P[WordPress publisher<br/>REST API]
    P --> D[(Draft in WordPress)]
    D --> R{Human review}
    R -->|approve| Live[Published]
    P --> E[Daily email summary]
```

1. **Queue.** `queue_manager.py` builds a queue of 64 unique posts (8 trades × 8 post types such as reviews, comparisons and how-to guides) and tracks which are done, pending or failed, so nothing repeats and failures can be retried.
2. **Write.** `content_generator.py` builds a prompt for each post from the trade's real pain points and tools, then calls the Anthropic API (Claude Haiku) to write it.
3. **Links and disclosure.** Placeholders in the draft are swapped for real links. Every link is marked `nofollow sponsored`, and every post gets an FTC disclosure and an author note.
4. **Image.** `image_fetcher.py` pulls a relevant featured image from the Unsplash API.
5. **Publish.** `wp_publisher.py` posts through the WordPress REST API using an Application Password, creating categories as needed. Posts are saved as **drafts** by default.
6. **Review.** I read every draft before it goes live. `alerter.py` emails a daily summary with links to each new draft.
7. **Schedule.** `bot.py --schedule` runs the whole thing once a day.

## Project layout

```
bot.py                  Entry point and command-line options
config/
  settings.py           Schedule, word counts, affiliate URLs (secrets come from .env)
  trades.py             Trades, their software, pain points and post types
modules/
  queue_manager.py      Post queue and progress tracking
  content_generator.py  Prompt building and Anthropic API calls
  wp_publisher.py       WordPress REST API publishing
  image_fetcher.py      Unsplash images
  alerter.py            Email and console summaries
SETUP.md                Full setup walkthrough
```

## Running it

```bash
pip3 install -r requirements.txt
cp .env.example .env        # then fill in your keys
python3 bot.py --test       # check the WordPress, Anthropic and Unsplash connections
python3 bot.py --once       # publish one post as a draft
python3 bot.py --status     # see queue progress
python3 bot.py --schedule   # run daily
```

See [SETUP.md](SETUP.md) for getting each API key and WordPress Application Password.

## Design choices

- **Drafts first.** Nothing publishes without a person reading it. `PUBLISH_STATUS` stays `"draft"` until the output is trusted.
- **Secrets stay out of the code.** API keys and passwords load from a `.env` file that git ignores.
- **Config, not code, defines the site.** The trades, tools and post types live in `config/`. Pointing the same modules at a different niche only takes new config files.
- **Fails safely.** `--test` checks every connection before a run. Failed posts are logged and marked in the queue instead of stopping the batch.

## Built with

Python · Anthropic API · WordPress REST API · Unsplash API · `requests` · `schedule` · SMTP email
