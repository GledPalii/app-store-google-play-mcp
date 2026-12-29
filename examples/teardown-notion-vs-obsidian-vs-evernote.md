# Live Cross-Platform Teardown: Notion vs Obsidian vs Evernote (iOS + Android)

Generated in **1,607 ms** at **868 tokens** (zero proxies, zero numeric IDs) using a single call to `compare_apps` on [bau-mcp/app-store-google-play-mcp](https://apify.com/bau-mcp/app-store-google-play-mcp).

## Exact MCP Request

```json
{
  "tool": "compare_apps",
  "arguments": {
    "app_queries": ["Notion", "Obsidian", "Evernote"],
    "platform": "both",
    "country": "us",
    "max_reviews": 30,
    "compact": true
  }
}
```

## Auto-Resolved Storefront Identifiers

| App | Apple App Store ID (iOS) | Google Play Package (Android) |
|---|---|---|
| **Notion** | `1232780281` | `notion.id` |
| **Obsidian** | `1557175442` | `md.obsidian` |
| **Evernote** | `281796108` | `com.evernote` |

## Side-by-Side Comparison Matrix (180 Live Reviews)

| App | iOS Rating | Android Rating | Blended | Total Ratings | 1–3★ Share | Top Pain Point | Regressions |
|---|---:|---:|---:|---:|---:|---|---:|
| **Notion** | 4.77★ | 4.63★ | 4.70★ | 507,703 | 55.0% | `crashes_bugs` (21.2%) | 2 |
| **Obsidian** | 4.51★ | 4.65★ | 4.58★ | 23,707 | 28.3% | `update_regression` (64.7%) | 1 |
| **Evernote** | 4.41★ | 3.47★ | 3.94★ | 1,923,688 | 70.0% | `billing_subscriptions` (28.6%) | 1 |

## Key Competitive Insights Surfaced Deterministically

1. **Obsidian — Concentrated Post-Update Backlash (`64.7%` `update_regression`):** Despite holding the lowest overall negative review rate (`28.3%`), nearly two-thirds of Obsidian's critical reviews point directly to a recent mobile UI redesign regression (*"after the update of 22 December everything is so hard to find on mobile"*).
2. **Evernote — Severe Android Parity & Billing Erosion (`0.94★` iOS-Android Gap):** Evernote shows the steepest cross-platform divide (`4.41★` iOS vs `3.47★` Android) and a `70.0%` critical share dominated by `billing_subscriptions` (`28.6%`) and account-access friction.
3. **Notion — Highest Blended Score (`4.70★`) with Recent Mobile Feature Friction:** Users praise Notion's all-in-one workspace while recent 1–3★ reviews cluster around mobile stability (`crashes_bugs`), missing mobile cover/icon upload after a recent release (`update_regression`), and free-tier page-limit frustration (`ads_paywall`).

## Run This Analysis Yourself (Free $5/mo Apify Credit)

- **1-Click OAuth 2.1 MCP Endpoint:** `https://mcp.apify.com/?tools=bau-mcp/app-store-google-play-mcp`
- **Apify Store Page:** https://apify.com/bau-mcp/app-store-google-play-mcp
