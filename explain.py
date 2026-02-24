def explain(lead):

    reasons = []

    if lead["demo"]:
        reasons.append("Requested demo")

    if lead["call_whatsapp"]:
        reasons.append("Called on WhatsApp")

    if lead["referral"]:
        reasons.append("Came from referral")

    return ", ".join(reasons)