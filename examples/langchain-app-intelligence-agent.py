"""Minimal LangChain / FastMCP example: Cross-platform iOS + Android competitor teardown in 2 seconds."""

from __future__ import annotations

import asyncio
import json
import os

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

APIFY_TOKEN = os.environ.get("APIFY_API_TOKEN", "<YOUR_APIFY_TOKEN>")
MCP_URL = "https://bau-mcp--app-store-google-play-mcp.apify.actor/mcp"


async def run_mobile_competitor_audit(apps: list[str], country: str = "us") -> dict:
    """Call compare_apps on the unified App Store & Google Play MCP server."""
    transport = StreamableHttpTransport(
        url=MCP_URL,
        headers={"Authorization": f"Bearer {APIFY_TOKEN}"},
    )
    async with Client(transport) as client:
        response = await client.call_tool(
            "compare_apps",
            {
                "app_queries": apps,
                "platform": "both",
                "country": country,
                "max_reviews": 40,
                "compact": True,
            },
        )
        return json.loads(response.content[0].text)


async def main() -> None:
    report = await run_mobile_competitor_audit(["Notion", "Obsidian", "Evernote"])
    print(report["markdown_table"])
    print("\nHighlights:", json.dumps(report["highlights"], indent=2))
    print("\nMeta:", json.dumps(report["_meta"], indent=2))


if __name__ == "__main__":
    asyncio.run(main())
