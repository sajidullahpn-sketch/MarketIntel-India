
def analyze_deal(data):

    quantity = data.get("quantity")
    price = data.get("price")
    deal_type = data.get("deal_type")
    buyer = data.get("buyer")
    seller = data.get("seller")

    if quantity is None or price is None:
        return {
            "status": "Incomplete Data",
            "message": "Deal information unavailable"
        }

    deal_value = quantity * price

    result = {
        "stock": data.get("stock", "Unknown"),
        "deal_type": deal_type,
        "buyer": buyer,
        "seller": seller,
        "quantity": quantity,
        "price": price,
        "deal_value": round(deal_value, 2)
    }

    if buyer and seller:
        result["status"] = "Deal Recorded"
    else:
        result["status"] = "Buyer/Seller Verification Needed"

    return result


def classify_deal(deal_type):

    if deal_type == "BULK":
        return "Bulk Deal"

    elif deal_type == "BLOCK":
        return "Block Deal"

    return "Unknown Deal Type"
  
