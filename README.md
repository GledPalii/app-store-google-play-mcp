# App Store & Google Play Reviews & Intelligence MCP (AI-First)

[![Add to Claude](https://img.shields.io/badge/Add_to-Claude-D97757?logo=claude&logoColor=white)](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=App%20Store%20%26%20Google%20Play%20MCP&connectorUrl=https%3A%2F%2Fmcp.apify.com%2F%3Ftools%3Dbau-mcp%2Fapp-store-google-play-mcp)

**Unified Apple App Store + Google Play reviews & app intelligence MCP server built for AI agents.** Pass a single app name or URL (no numeric Apple IDs, no proxy setup, no cookies) to get clean, token-efficient JSON with iOS + Android ratings, reviews, 1–3 star pain-point clusters, competitor comparisons, and version regression alerts in 2–4 seconds.

Engineered specifically for **Claude, ChatGPT, Cursor, Windsurf, VS Code, n8n, LangChain, and CrewAI** — replacing legacy two-actor scraping pipelines and raw 400 KB review dumps with deterministic, context-friendly mobile intelligence.

> **Try immediately in 2 seconds ($0.00):** Click **Start** in Apify Console with the prefilled `demo_self_test` action to preview a complete offline iOS + Android rating gap, 8-category pain-point breakdown, v4.2.0 version regression alert, and 3-app competitor matrix at zero event cost.

---

## Why AI Agents Choose This Server Over Legacy App Scrapers

- **Zero-Friction Auto-Resolution:** Pass a plain app name (`"Notion"`), an Apple App Store URL, a Google Play URL, an Apple numeric ID (`1232780281`), or an Android package ID (`notion.id`). Both iOS and Android are resolved concurrently — no guessing numeric Apple IDs and no juggling separate iOS and Android actors.
- **Zero Proxies, Zero Cookies, Zero External API Keys:** Runs 100% on public Apple App Store and Google Play HTTP endpoints inside `256 MB RAM` in 2–4 seconds.
- **Token-Budget Hygiene (`compact=True` Default):** Strips null fields, omits avatar/screenshot bloat, truncates review text cleanly (`<= 280 chars`), and returns a `_meta` block (`platforms_fetched`, `reviews_analyzed`, `estimated_tokens`, `elapsed_ms`, `partial_warnings`).
- **Deterministic Analytics Engine:** Tags every 1–3 star review across an **8-category pain-point taxonomy**, flags **version regressions** (`>= 0.8★` drop with `>= 3` reviews), computes **iOS vs Android parity gaps**, and scores **cross-competitor product wedge opportunities** with zero LLM hallucination.
- **Self-Healing Agent Errors:** If one store times out or rate-limits, the other platform's data still returns cleanly with `partial_warnings`. If an app name is ambiguous, the server returns `status: "not_found"` with top 5 `suggested_candidates` and an exact `agent_hint`.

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

## Quick Connect (2 Ways to Connect Any AI Client)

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

### Python (`fastmcp` Client)

```python
import asyncio
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

async def main():
    transport = StreamableHttpTransport(
        url="https://bau-mcp--app-store-google-play-mcp.apify.actor/mcp",
        headers={"Authorization": "Bearer <YOUR_APIFY_TOKEN>"},
    )
    async with Client(transport) as client:
        res = await client.call_tool(
            "analyze_app_reviews",
            {"app_query": "Notion", "platform": "both", "max_reviews": 50},
        )
        print(res.content[0].text)

asyncio.run(main())
```

---

## Example Output: Competitor Teardown Matrix (`compare_apps`)

| App | iOS Rating | Android Rating | Blended | Total Ratings | 1–3★ Share | Top Pain Point | Regressions |
|---|---:|---:|---:|---:|---:|---|---:|
| FocusFlow Tasks | 4.65★ | 4.22★ | 4.44★ | 79,650 | 56.2% | `update_regression` (77.8%) | 2 |
| TaskVault Pro | 4.78★ | 4.61★ | 4.70★ | 131,400 | 33.3% | `billing_subscriptions` (100.0%) | 0 |
| PlanMate Free | 3.95★ | 3.80★ | 3.88★ | 48,000 | 66.7% | `ads_paywall` (100.0%) | 0 |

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

## Security, Privacy & Reliability

- **Strict SSRF Host Allowlist:** When URLs are supplied, only `apps.apple.com`, `itunes.apple.com`, and `play.google.com` over HTTP(S) are permitted; private/loopback/metadata IPs and arbitrary external hosts are rejected immediately.
- **Stateless Zero-Retention Processing:** Standby MCP requests execute strictly in ephemeral container memory (`RAM`) with zero persistent storage of user prompts or outputs — see [PRIVACY.md](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/PRIVACY.md).
- **n8n Automation Template:** Import the ready-to-run release regression alert workflow from [examples/n8n-app-review-alerts-workflow.json](https://github.com/GledPalii/app-store-google-play-mcp/blob/main/examples/n8n-app-review-alerts-workflow.json).

## Registry & Directory Links

- **Official MCP Registry:** [io.github.GledPalii/app-store-google-play-mcp](https://registry.modelcontextprotocol.io/v0.1/servers?search=app-store-google-play-mcp)
- **Glama MCP Connector:** [glama.ai/mcp/connectors/io.github.GledPalii/app-store-google-play-mcp](https://glama.ai/mcp/connectors/io.github.GledPalii/app-store-google-play-mcp)
- **Apify Store Listing:** [apify.com/bau-mcp/app-store-google-play-mcp](https://apify.com/bau-mcp/app-store-google-play-mcp)
- **GitHub Docs & Examples:** [github.com/GledPalii/app-store-google-play-mcp](https://github.com/GledPalii/app-store-google-play-mcp)

[![M8ven Score](https://m8ven.ai/badge/mcp/gledpalii-app-store-google-play-mcp-7cmsav?v=6b33836073f92d8024900d084503e67a31bbe755dd03a4348a29e4e7)](https://m8ven.ai/mcp/gledpalii-app-store-google-play-mcp-7cmsav?s=readme)



*Keywords: Apple App Store MCP, Google Play MCP, App Store reviews API, Google Play reviews scraper alternative, iOS vs Android comparison, app rating analytics, 1-star pain points, version regression detection, mobile competitor intelligence, ASO MCP server, AI agent app intelligence.*
