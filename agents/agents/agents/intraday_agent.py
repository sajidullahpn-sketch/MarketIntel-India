def analyze_intraday(data):

    price = data.get("price")
    ema9 = data.get("ema9")
    ema20 = data.get("ema20")
    rsi = data.get("rsi")
    volume = data.get("volume")
    avg_volume = data.get("avg_volume")

    if None in (price, ema9, ema20, rsi, volume, avg_volume):
        return {
            "status": "Incomplete Data",
            "message": "Intraday data unavailable"
        }

    score = 0
    signals = []
    risks = []

    if price > ema9 > ema20:
        score += 30
        signals.append("Bullish EMA Setup")

    if 50 <= rsi <= 70:
        score += 20
        signals.append("Positive RSI")

    if volume > avg_volume:
        score += 30
        signals.append("Above Average Volume")

    if rsi > 75:
        risks.append("RSI is overbought")

    if score >= 70:
        rating = "Strong Setup"
    elif score >= 40:
        rating = "Watchlist"
    else:
        rating = "Weak Setup"

    return {
        "score": score,
        "rating": rating,
        "signals": signals,
        "risks": risks
    }
