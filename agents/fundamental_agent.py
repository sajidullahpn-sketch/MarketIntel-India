
def analyze_fundamentals(data):
    """
    Fundamental Analysis Agent
    Analyzes company financial metrics.
    """

    score = 0
    report = []
    risks = []

    # Revenue Growth
    revenue = data.get("revenue_growth")

    if revenue is not None:
        if revenue >= 0.15:
            score += 20
            report.append("Strong Revenue Growth")
        elif revenue > 0:
            score += 10
            report.append("Positive Revenue Growth")
        else:
            risks.append("Revenue Growth is weak")
    else:
        risks.append("Revenue data unavailable")

    # Profit Growth
    profit = data.get("profit_growth")

    if profit is not None:
        if profit >= 0.20:
            score += 20
            report.append("Strong Profit Growth")
        elif profit > 0:
            score += 10
            report.append("Positive Profit Growth")
        else:
            risks.append("Profit Growth is weak")
    else:
        risks.append("Profit data unavailable")

    # ROE
    roe = data.get("roe")

    if roe is not None:
        if roe >= 0.15:
            score += 15
            report.append("Good ROE")
        elif roe > 0:
            score += 7
        else:
            risks.append("Weak ROE")

    # ROCE
    roce = data.get("roce")

    if roce is not None:
        if roce >= 0.15:
            score += 15
            report.append("Good ROCE")
        elif roce > 0:
            score += 7
        else:
            risks.append("Weak ROCE")

    # Debt to Equity
    debt = data.get("debt_to_equity")

    if debt is not None:
        if debt <= 0.5:
            score += 15
            report.append("Low Debt")
        elif debt <= 1:
            score += 8
        else:
            risks.append("High Debt")

    # Operating Cash Flow
    cashflow = data.get("operating_cash_flow")

    if cashflow is not None:
        if cashflow > 0:
            score += 15
            report.append("Positive Operating Cash Flow")
        else:
            risks.append("Negative Operating Cash Flow")

    if score >= 80:
        rating = "Strong"
    elif score >= 60:
        rating = "Good"
    elif score >= 40:
        rating = "Average"
    else:
        rating = "Weak"

    return {
        "score": score,
        "rating": rating,
        "report": report,
        "risks": risks
    }
  
