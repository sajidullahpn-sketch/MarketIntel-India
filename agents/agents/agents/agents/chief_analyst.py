def chief_analysis(reports):

    summary = []
    risks = []

    fundamental = reports.get("fundamental", {})
    swing = reports.get("swing", {})
    intraday = reports.get("intraday", {})
    fii_dii = reports.get("fii_dii", {})

    # Fundamental Analysis
    if fundamental.get("rating"):
        summary.append(
            "Fundamental Rating: " + fundamental["rating"]
        )

    # Swing Analysis
    if swing.get("rating"):
        summary.append(
            "Swing Setup: " + swing["rating"]
        )

    # Intraday Analysis
    if intraday.get("rating"):
        summary.append(
            "Intraday Setup: " + intraday["rating"]
        )

    # FII/DII Analysis
    if fii_dii.get("fii_status"):
        summary.append(fii_dii["fii_status"])

    if fii_dii.get("dii_status"):
        summary.append(fii_dii["dii_status"])

    # Collect Risks
    for report in reports.values():
        if isinstance(report, dict):
            risks.extend(report.get("risks", []))

    return {
        "market_summary": summary,
        "risk_factors": risks,
        "final_status": (
            "Analysis Completed"
            if summary else "Insufficient Data"
        )
    }
