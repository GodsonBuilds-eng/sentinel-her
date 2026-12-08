# Sentinel HER - AI Scam Detector
def check_message(message):
    m = message.lower()
    score = 0
    reasons = []
    if "visa" in m and "money" in m:
        score += 30
        reasons.append("Asked for money for visa - classic marriage scam trick")
    if "send me money" in m or "send money" in m:
        score += 25
        reasons.append("Asked you to send money")
    if "marry" in m and "love" in m:
        score += 20
        reasons.append("Promised marriage very fast - love-bombing")
    if "private photo" in m or "nude" in m or "send your picture" in m:
        score += 25
        reasons.append("Asked for private photos - can lead to blackmail")
    if "don't tell" in m or "keep it secret" in m:
        score += 20
        reasons.append("Told you to keep it secret from family - danger sign")
    if score >= 70:
        verdict = "RED - HIGH SCAM RISK - DO NOT SEND MONEY OR PHOTOS"
        action = "Block him. Tell a trusted adult. Do not reply."
    elif score >= 40:
        verdict = "YELLOW - CAUTION - Be Careful"
        action = "Do not send money. Ask a trusted adult to check."
    else:
        verdict = "GREEN - Looks Safe - Still Be Careful"
        action = "Stay safe. Never send money to someone you have not met."
    return {"scam_score": min(score, 100), "verdict": verdict, "reasons": reasons, "action": action}

print(check_message("My love, I want to marry you, please send me money for my visa, don't tell your family"))
