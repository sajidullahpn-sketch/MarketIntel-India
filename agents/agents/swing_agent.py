def analyze_swing(data):

    price = data.get("price")
    ema20 = data.get("ema20")
    ema100 = data.get("ema100")
    rsi = data.get("rsi")
    return_4m = data.get("return_4m")

    score = 0
    signals = []
    risks = []

    if None in (price, ema20, ema100, rsi, return_4m):
        return {
            "status": "Incomplete Data",
            "message": "Swing analysis data unavailable"
        }

    if price > ema20:
        score += 20
        signals.append("Price above EMA 20")

    if ema20 > ema100:
        score += 20
        signals.append("EMA 20 above EMA 100")

    if 50 <= rsi <= 70:
        score += 20
        signals.append("Healthy RSI")

    if return_4m < 30:
        score += 20
        signals.append("Not excessively extended")
    else:
        risks.append("Stock has already rallied strongly")

    if price > ema100:
        score += 20
        signals.append("Long-term trend positive")

    if score >= 80:
        rating = "Strong Setup"
    elif score >= 60:
        rating = "Watchlist"
    else:
        rating = "Weak Setup"

    return {
        "score": score,
        "rating": rating,
        "signals": signals,
        "risks": risks
    }
