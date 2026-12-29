"""CrewAI / Autonomous PM Agent example: Mine 1-3 star category complaints & detect release regressions."""

from __future__ import annotations

import asyncio
import json
import os

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

APIFY_TOKEN = os.environ.get("APIFY_API_TOKEN", "<YOUR_APIFY_TOKEN>")
MCP_URL = "https://bau-mcp--app-store-google-play-mcp.apify.actor/mcp"


async def scan_niche_opportunities(keyword: str, top_n: int = 3) -> dict:
    """Discover top competing apps for a keyword and rank 0-100 product wedge opportunities."""
    transport = StreamableHttpTransport(
        url=MCP_URL,
        headers={"Authorization": f"Bearer {APIFY_TOKEN}"},
    )
    async with Client(transport) as client:
        res = await client.call_tool(
            "find_category_pain_opportunities",
            {
                "keyword": keyword,
                "top_n": top_n,
                "platform": "both",
                "country": "us",
                "max_reviews": 30,
                "compact": True,
            },
        )
        return json.loads(res.content[0].text)


async def main() -> None:
    data = await scan_niche_opportunities("habit tracker", top_n=3)
    print(data["summary"])
    for opp in data.get("wedge_opportunities", [])[:5]:
        print(
            f"- [{opp['opportunity_score']}/100] {opp['label']} "
            f"({opp['total_mentions']} mentions across {', '.join(opp['affected_competitors'])})"
        )
        print(f"  Wedge strategy: {opp['product_wedge_strategy']}")


if __name__ == "__main__":
    asyncio.run(main())
