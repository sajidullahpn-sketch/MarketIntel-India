def analyze_fii_dii(data):

    fii_buy = data.get("fii_buy")
    fii_sell = data.get("fii_sell")
    dii_buy = data.get("dii_buy")
    dii_sell = data.get("dii_sell")

    if None in (fii_buy, fii_sell, dii_buy, dii_sell):
        return {
            "status": "Incomplete Data",
            "message": "FII/DII data unavailable"
        }

    fii_net = fii_buy - fii_sell
    dii_net = dii_buy - dii_sell

    if fii_net > 0:
        fii_status = "FII Buying"
    elif fii_net < 0:
        fii_status = "FII Selling"
    else:
        fii_status = "FII Neutral"

    if dii_net > 0:
        dii_status = "DII Buying"
    elif dii_net < 0:
        dii_status = "DII Selling"
    else:
        dii_status = "DII Neutral"

    return {
        "fii_net": round(fii_net, 2),
        "dii_net": round(dii_net, 2),
        "fii_status": fii_status,
        "dii_status": dii_status
    }
