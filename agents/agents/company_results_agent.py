def analyze_company_results(data):

    revenue_growth = data.get("revenue_growth")
    profit_growth = data.get("profit_growth")
    eps_growth = data.get("eps_growth")

    if None in (revenue_growth, profit_growth, eps_growth):
        return {
            "status": "Incomplete Data",
            "message": "Company results data unavailable"
        }

    score = 0
    report = []
    risks = []

    if revenue_growth > 0:
        score += 30
        report.append("Revenue Growth Positive")
    else:
        risks.append("Revenue Decline")

    if profit_growth > 0:
        score += 40
        report.append("Profit Growth Positive")
    else:
        risks.append("Profit Decline")

    if eps_growth > 0:
        score += 30
        report.append("EPS Growth Positive")
    else:
        risks.append("EPS Decline")

    if score >= 80:
        rating = "Strong"
    elif score >= 50:
        rating = "Average"
    else:
        rating = "Weak"

    return {
        "score": score,
        "rating": rating,
        "report": report,
        "risks": risks
    }
