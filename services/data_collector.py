import httpx

async def fetch_market_data(sector: str):
    url = f"https://api.duckduckgo.com/?q={sector}+india+market+news&format=json"
    async with httpx.AsyncClient() as client:
        res = await client.get(url)
        data = res.json()

    results = []
    for topic in data.get("RelatedTopics", []):
        if "Text" in topic:
            results.append(topic["Text"])

    return results[:5]
