# Privacy Policy — App Store & Google Play Reviews & Intelligence MCP Server

**Effective Date:** December 29, 2026  
**Operator:** BAU MCP (`https://apify.com/bau-mcp`)  
**Service:** `bau-mcp/app-store-google-play-mcp` (`io.github.GledPalii/app-store-google-play-mcp`)  
**Contact:** `gledpalii@gmail.com`

---

## 1. Stateless Processing & Zero Retention

The **App Store & Google Play Reviews & Intelligence MCP Server** operates as a **strictly stateless, RAM-only intelligence service**:

- **No Persistent Storage in Standby MCP Mode:** When invoked over Streamable HTTP (`/mcp`) in Apify Standby mode, all app queries, keywords, and retrieved public storefront metadata and reviews are processed strictly in ephemeral container memory (`RAM`) for the duration of the single HTTP request and immediately discarded when the JSON-RPC response completes.
- **Public Storefront Data Only:** The server retrieves only publicly visible application metadata and public user reviews from Apple App Store (`itunes.apple.com`, `apps.apple.com`) and Google Play (`play.google.com`). It never requests user credentials, private App Store Connect keys, cookies, or personal account sessions.
- **Zero Third-Party LLM or Ad-Tech Data Sharing:** All pain-point clustering, version regression detection, cross-platform gap calculations, and competitor scoring execute deterministically in Python inside the isolated Apify container. Queries are never sent to external LLMs, data brokers, or advertising networks.
- **Strict SSRF Protection:** Outbound requests are restricted exclusively to official Apple App Store and Google Play domains (`apps.apple.com`, `itunes.apple.com`, `play.google.com`). Private IP ranges, loopback addresses, cloud metadata endpoints, and arbitrary third-party URLs are strictly blocked.

## 2. Apify Platform Run Storage (Normal Actor Runs & OAuth MCP)

When executed via Apify Console Normal Runs, REST API, or Apify's OAuth 2.1 router (`https://mcp.apify.com/?tools=bau-mcp/app-store-google-play-mcp`), inputs and dataset items are stored solely inside **your own private Apify account** subject to your retention settings and the [Apify Privacy Policy](https://apify.com/privacy-policy). The Operator (`BAU MCP`) cannot view private run inputs or private datasets inside customer Apify accounts.

## 3. Usage Billing Telemetry

Only anonymized Pay-Per-Event counts (e.g., `app-search`, `app-profile`, `app-reviews-analyze`, `app-compare`, `app-opportunity-scan`, `app-export-csv`) are recorded by Apify's platform billing system. No query payloads or personal data are attached to billing events.

## 4. Contact

For security disclosures, enterprise questionnaires, or privacy inquiries, contact: **gledpalii@gmail.com**.
