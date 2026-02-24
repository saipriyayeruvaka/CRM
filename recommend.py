def recommend(score):

    if score >= 80:
        return "Call immediately"

    elif score >= 60:
        return "Follow up tomorrow"

    else:
        return "Send email"