def analyze_market_news(news_items):

    results = []

    for news in news_items:

        title = news.get("title", "Unknown News")
        impact = news.get("impact", "Unknown")
        market = news.get("market", "Global")
        sentiment = news.get("sentiment", "Neutral")

        results.append({
            "title": title,
            "market": market,
            "sentiment": sentiment,
            "impact": impact
        })

    return {
        "total_news": len(results),
        "news_analysis": results
    }
