import re
from langdetect import detect

URL_REGEX = r"https?://[^\s]+"
EMAIL_REGEX = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
PHONE_REGEX = r"\+?\d[\d\s\-]{7,}"

def extract_entities(text: str):
    return {
        "urls": re.findall(URL_REGEX, text),
        "emails": re.findall(EMAIL_REGEX, text),
        "phone_numbers": re.findall(PHONE_REGEX, text)
    }

def classify_scam(text: str):
    t = text.lower()
    if "verify" in t or "login" in t:
        return "phishing", "credential_theft"
    if "crypto" in t or "investment" in t:
        return "investment_scam", "financial_fraud"
    return "unknown", "unknown"

def extract_tactics(text: str):
    tactics = []
    t = text.lower()
    if "urgent" in t:
        tactics.append("urgency")
    if "account will be closed" in t:
        tactics.append("fear")
    return tactics

def analyze_message(text: str):
    scam_type, intent = classify_scam(text)
    return {
        "scam_type": scam_type,
        "intent": intent,
        "entities": extract_entities(text),
        "social_engineering_tactics": extract_tactics(text),
        "language": detect(text),
        "confidence_score": 0.9 if scam_type != "unknown" else 0.4
    }
