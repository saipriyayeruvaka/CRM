def calculate_score(lead):

    score = 0

    if lead["demo"]:
        score += 30

    if lead["call_whatsapp"]:
        score += 30

    if lead["referral"]:
        score += 20

    from datetime import datetime

    days = (datetime.now().date() - lead["enquiry_date"]).days

    if days <= 7:
        score += 20

    return min(score, 100)