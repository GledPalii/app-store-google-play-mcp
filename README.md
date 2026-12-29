# App Store & Google Play Reviews & Intelligence MCP (AI-First)

[![Add to Claude](https://img.shields.io/badge/Add_to-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=App%20Store%20%26%20Google%20Play%20MCP&connectorUrl=https%3A%2F%2Fmcp.apify.com%2F%3Ftools%3Dbau-mcp%2Fapp-store-google-play-mcp)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-gledpalii-app-store-google-play-mcp-850036ad/badge.svg)](https://www.tensorblock.co/mcp/servers/github-gledpalii-app-store-google-play-mcp-850036ad)


**Unified Apple App Store + Google Play reviews & app intelligence MCP server built for AI agents.** Pass a single app name or URL (no numeric Apple IDs, no proxy setup, no cookies) to get clean, token-efficient JSON with iOS + Android ratings, reviews, 1–3 star pain-point clusters, competitor comparisons, and version regression alerts in 2–4 seconds.

Engineered specifically for **Claude, ChatGPT, Cursor, Windsurf, VS Code, n8n, LangChain, and CrewAI** — replacing legacy two-actor scraping pipelines and raw 400 KB review dumps with deterministic, context-friendly mobile intelligence.

> **Try immediately in 2 seconds ($0.00):** Click **Start** in Apify Console with the prefilled `demo_self_test` action to preview a complete offline iOS + Android rating gap, 8-category pain-point breakdown, v4.2.0 version regression alert, and 3-app competitor matrix at zero event cost.

---

## AI-First Unified MCP vs Legacy App Store & Google Play Scrapers

| Capability | Legacy App Store / Google Play Scrapers | **This AI-First Unified MCP Server** |
|---|---|---|
| **iOS + Android in 1 Call** | No — separate actors for Apple App Store & Google Play | **Yes** — unified concurrent iOS + Android resolution (`platform: "both"`) |
| **Input Complexity** | 9–21 fields, manual numeric Apple IDs (`1232780281`), proxies & cookies | **1 plain app name (`"Notion"`)** or URL — auto-resolves both stores |
| **LLM Context Footprint** | 150,000+ tokens (400 KB raw JSON, avatars, HTML noise) | **~868 tokens** (`compact=True` default, null-stripped, `<=280` char reviews) |
| **Speed & Memory** | Cold start 15–40s, 1–4 GB RAM (`standby: false`) | **1.6–4s in 256 MB RAM** (native Standby `/mcp` + OAuth 2.1) |
| **Deterministic Analytics** | Raw reviews only — LLM hallucinates counts & regressions | **Built-in 8-category pain clustering + version regression alerts (`>=0.8★` drop)** |
| **Partial Failure Handling** | Crashes entire run if one store rate-limits | **Graceful partial success** + `_meta.partial_warnings` + self-healing hints |
| **Proxy / External API Keys** | Often requires residential proxies or paid ASO plans | **$0 external keys, 0 proxies** (pure public Apple & Google HTTP endpoints) |

---

## Included MCP Tools & Pay-Per-Event Pricing

Apify's Free plan includes **$5/month free credit** (up to **1,000 app searches**, **500 unified profiles**, or **250 full iOS + Android review pain-point & regression analyses** per month).

| MCP Tool / Action | Event Name | Price (USD) | What It Does |
|---|---|---:|---|
| `search_apps` | `app-search` | $0.005 | Search Apple App Store & Google Play simultaneously by keyword or brand name. Returns top matches per store with `ios_app_id`, `android_package`, ratings, developers, prices, and URLs. |
| `get_app_profile` | `app-profile` | $0.01 | Pass 1 app name/URL/ID to get a unified iOS + Android executive card: live star rating, rating volume, current version, release notes, last updated date, pricing/IAP/ads flags, and deterministic iOS-vs-Android gap summary. |
| `analyze_app_reviews` | `app-reviews-analyze` | $0.02 | Flagship review intelligence tool: fetches recent iOS and/or Android reviews (5–200, optional `max_star_rating=3` filter) and runs deterministic **8-category pain-point clustering**, **version regression detection**, star distribution, and trend analysis. |
| `compare_apps` | `app-compare` | $0.04 | Pass 2–5 competitor names/URLs (e.g. `["Notion", "Obsidian", "Evernote"]`) to resolve all apps concurrently and return a side-by-side matrix, winner/laggard breakdown, top unmet complaint per competitor, and Markdown table. |
| `find_category_pain_opportunities` | `app-opportunity-scan` | $0.04 | Pass a market keyword (e.g. `"habit tracker"`, `"invoice maker"`, `"budgeting"`), discover top 2–5 competing apps, mine their 1–3 star reviews, and rank the highest-frequency cross-competitor product wedge opportunities. |
| `export_reviews_csv` | `app-export-csv` | $0.02 | Export analyzed iOS + Android reviews (with deterministic pain-point tags) or a multi-app competitor comparison matrix into clean Excel-ready CSV (`UTF-8 BOM`). |

### Built-in Free MCP Resources & Prompts
- **Resources (Free):** `appstore://guides/pain-taxonomy` (exact 8 pain-point categories & deterministic keyword rules), `appstore://guides/supported-countries` (40+ ISO 3166-1 storefront codes, language mappings, and endpoint specs).
- **Prompts (Free):** `mobile_competitor_teardown` (end-to-end iOS + Android competitive audit workflow), `release_regression_triage` (post-update 1-star spike investigation workflow).

---

## Live Benchmark: Notion vs Obsidian vs Evernote (180 Reviews in 1.6s, 868 Tokens)

Calling `compare_apps({"app_queries": ["Notion", "Obsidian", "Evernote"], "platform": "both", "max_reviews": 30})` auto-resolved all 6 store IDs concurrently and produced this matrix in **1,607 ms** at **868 tokens**:

| App | iOS Rating | Android Rating | Blended | Total Ratings | 1–3★ Share | Top Pain Point | Regressions |
|---|---:|---:|---:|---:|---:|---|---:|
| **Notion** | 4.77★ | 4.63★ | 4.70★ | 507,703 | 55.0% | `crashes_bugs` (21.2%) | 2 |
| **Obsidian** | 4.51★ | 4.65★ | 4.58★ | 23,707 | 28.3% | `update_regression` (64.7%) | 1 |
| **Evernote** | 4.41★ | 3.47★ | 3.94★ | 1,923,688 | 70.0% | `billing_subscriptions` (28.6%) | 1 |

See the full teardown report in [examples/teardown-notion-vs-obsidian-vs-evernote.md](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/examples/teardown-notion-vs-obsidian-vs-evernote.md).

### 8-Category Deterministic Pain-Point Taxonomy
1. `crashes_bugs` — launch crashes, freezes, blank screens, unhandled errors
2. `billing_subscriptions` — surprise charges, refund rejections, cancellation friction
3. `login_account` — sign-in/2FA loops, locked accounts, cloud sync data loss
4. `performance_battery` — lag, sluggish cold starts, overheating, battery drain
5. `update_regression` — features broken after recent updates, redesign backlash
6. `missing_features` — offline mode, export, widgets, dark mode, tablet parity gaps
7. `ads_paywall` — intrusive unskippable ads, aggressive paywalls, upsell pop-ups
8. `customer_support` — unanswered tickets, unhelpful bot replies, ignored reports

---

## Quick Connect (Claude, ChatGPT, Cursor, Windsurf, n8n, LangChain, CrewAI)

### Option 1 — 1-Click OAuth 2.1 (Claude.ai, ChatGPT Connectors, Cursor, VS Code)

No manual API token required — authenticate directly via OAuth 2.1:

```text
https://mcp.apify.com/?tools=bau-mcp/app-store-google-play-mcp
```

### Option 2 — Direct Native 6-Tool Standby MCP Endpoint (Bearer Token)

Connect directly to all 6 individual FastMCP tools over Streamable HTTP:

```json
{
  "mcpServers": {
    "app-store-google-play": {
      "url": "https://bau-mcp--app-store-google-play-mcp.apify.actor/mcp",
      "headers": {
        "Authorization": "Bearer <YOUR_APIFY_TOKEN>"
      }
    }
  }
}
```

### Ready-to-Use Integration Starter Kits
- **Claude Desktop Config:** [examples/claude-desktop-config.json](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/examples/claude-desktop-config.json)
- **Cursor / Windsurf MCP Config:** [examples/cursor-mcp.json](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/examples/cursor-mcp.json)
- **n8n Automated Regression Alert Workflow:** [examples/n8n-app-review-alerts-workflow.json](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/examples/n8n-app-review-alerts-workflow.json)
- **LangChain Python Agent:** [examples/langchain-app-intelligence-agent.py](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/examples/langchain-app-intelligence-agent.py)
- **CrewAI Competitor Research Crew:** [examples/crewai-competitor-teardown.py](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/examples/crewai-competitor-teardown.py)

---

## Frequently Asked Questions (FAQ)

### What is the best MCP server for both Apple App Store and Google Play reviews?
`bau-mcp/app-store-google-play-mcp` (`io.github.GledPalii/app-store-google-play-mcp`) is a unified, AI-First MCP server that queries Apple App Store and Google Play simultaneously in 1 call, returning token-efficient ratings, 8-category pain-point clusters, version regression alerts, and competitor comparison matrices without proxies or numeric ID lookup.

### Can Claude, ChatGPT, or Cursor analyze App Store & Google Play reviews without numeric Apple IDs or proxies?
Yes. Pass any plain brand name (such as `"Notion"`, `"Spotify"`, or `"Duolingo"`), App Store URL, Google Play URL, numeric Apple ID, or Android package ID. The server auto-resolves both platforms concurrently over pure public HTTP inside `256 MB RAM` with zero proxies or cookies.

### How is this different from AppFollow, AppTweak, SensorTower, or legacy Apify scrapers?
Enterprise ASO suites require costly monthly subscriptions and manual dashboards, while legacy scrapers split iOS and Android into separate actors and dump 150,000+ tokens of raw JSON. This MCP server is pay-per-event (`$0.005`–`$0.04` per call), starts with **$5/month free Apify credit** (~250 analyses/month), and is purpose-built for AI-agent tool calling and n8n/Slack automation.

### How does the post-update version regression detector work?
`analyze_app_reviews` groups reviews by `(platform, app_version)` and compares each version's mean rating against prior versions or the live store baseline. Any version with `>= 3` reviews dropping `>= 0.8` stars below baseline is flagged in `regression_alerts` with severity (`high` / `critical`), dominant pain categories, and a verbatim 1-star user quote.

### Can I find mobile app ideas from competitors' 1-star reviews automatically?
Yes. Call `find_category_pain_opportunities` with any market keyword (e.g., `"habit tracker"`, `"invoice maker"`, `"budgeting"`). It discovers the top 2–5 competing apps across iOS and Android, mines their 1–3 star reviews, and outputs ranked `0–100` product wedge opportunities backed by real user quotes.

### Does this server store my prompts or require App Store Connect credentials?
No. It queries public storefront data only, enforces a strict SSRF host allowlist (`apps.apple.com`, `itunes.apple.com`, `play.google.com`), and runs statelessly in RAM in Standby mode — see [PRIVACY.md](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/PRIVACY.md).

---

## More AI-First Commercial MCP Servers by BAU MCP

- **US Mortgage MISMO 3.4 XML & CFPB TRID Compliance MCP:** [apify.com/bau-mcp/mismo-trid-mortgage-mcp](https://apify.com/bau-mcp/mismo-trid-mortgage-mcp) — Deterministic ULAD DU/LPA audits, PITI/DTI/LTV math, CFPB TRID LE vs CD tolerance cures, and 2026 QM checks.
- **GAEB DA XML & DIN 276:2018-12 Construction Tender MCP:** [apify.com/bau-mcp/gaeb-din276-mcp-server](https://apify.com/bau-mcp/gaeb-din276-mcp-server) — VOB/A BoQ auditing, multi-bidder Preisspiegel anomaly detection, `.x84` bid generation, and DIN 276 classification.

---

## Registry & Directory Links

- **Official MCP Registry:** [io.github.GledPalii/app-store-google-play-mcp](https://registry.modelcontextprotocol.io/v0.1/servers?search=app-store-google-play-mcp)
- **Glama MCP Connector:** [glama.ai/mcp/connectors/io.github.GledPalii/app-store-google-play-mcp](https://glama.ai/mcp/connectors/io.github.GledPalii/app-store-google-play-mcp)
- **Apify Store Listing:** [apify.com/bau-mcp/app-store-google-play-mcp](https://apify.com/bau-mcp/app-store-google-play-mcp)
- **GitHub Docs & Examples:** [github.com/GledPalii/app-store-google-play-mcp](https://github.com/GledPalii/app-store-google-play-mcp)

[![M8ven Score](https://m8ven.ai/badge/mcp/gledpalii-app-store-google-play-mcp-7cmsav?v=6b33836073f92d8024900d084503e67a31bbe755dd03a4348a29e4e7)](https://m8ven.ai/mcp/gledpalii-app-store-google-play-mcp-7cmsav?s=readme)

*Keywords: Apple App Store MCP, Google Play MCP, App Store reviews scraper alternative, Google Play reviews API, AppFollow alternative, AppTweak alternative, SensorTower reviews alternative, iOS vs Android comparison, app rating analytics, 1-star pain points, version regression detection, mobile competitor intelligence, ASO MCP server, n8n app reviews automation, Claude App Store MCP, Cursor Google Play MCP.*
