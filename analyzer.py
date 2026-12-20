import re
import os
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.joblib")
_ML_MODEL = None

SUSPICIOUS_TLDS = {".xyz", ".top", ".click", ".tk", ".ml", ".ga", ".cf", ".gq", ".zip", ".buzz", ".work", ".loan"}
URL_SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "rb.gy", "is.gd", "shorturl.at", "cutt.ly", "goo.gl", "ow.ly"}

RULES = [
    ("otp_request", 30, [
        r"\botp\b", r"one[- ]time[- ]password", r"verification code", r"share.*code",
        r"cvv", r"pin\b", r"mpin", r"upi\s*pin", r"secret code"
    ]),
    ("urgency_threat", 20, [
        r"\burgent\b", r"immediately", r"within\s*\d+\s*(hour|hr|min|minute|day)",
        r"account.*(block|suspend|deactivat|freeze|close)", r"final notice", r"last warning",
        r"act now", r"expires? today", r"legal action", r"arrest", r"police"
    ]),
    ("banking_kyc", 18, [
        r"\bkyc\b", r"pan\s*card", r"aadhaar", r"bank\s*account", r"sbi", r"hdfc", r"icici",
        r"axis\s*bank", r"paytm", r"phonepe", r"gpay", r"credit\s*card", r"debit\s*card",
        r"electricity\s*bill", r"power\s*cut", r"update\s*your\s*details"
    ]),
    ("prize_lottery", 18, [
        r"congratulations", r"won\s*(rs\.?|inr|₹|\$)?\s*[\d,]+", r"lottery", r"lucky\s*draw",
        r"jackpot", r"cash\s*prize", r"claim\s*now", r"free\s*gift", r"reward\s*points"
    ]),
    ("job_loan_scam", 15, [
        r"work\s*from\s*home", r"earn\s*(rs\.?|₹|\$)?\s*[\d,]+\s*(daily|per\s*day)",
        r"part[- ]time\s*job", r"instant\s*loan", r"no\s*credit\s*check", r"pre[- ]approved",
        r"investment\s*double", r"guaranteed\s*return"
    ]),
]

URL_REGEX = re.compile(
    r"(https?://[^\s]+|www\.[^\s]+|[a-zA-Z0-9-]+\.(?:com|in|net|org|xyz|top|click|tk|ly|co|info|biz)(?:/[^\s]*)?)",
    re.IGNORECASE,
)


def _load_ml_model():
    global _ML_MODEL
    if _ML_MODEL is None and os.path.exists(MODEL_PATH):
        try:
            import joblib
            _ML_MODEL = joblib.load(MODEL_PATH)
        except Exception:
            _ML_MODEL = False
    return _ML_MODEL if _ML_MODEL else None


def get_ml_probability(text: str):
    model = _load_ml_model()
    if model is None or not text:
        return None
    try:
        proba = model.predict_proba([text])[0][1]
        return float(proba)
    except Exception:
        return None


def extract_urls(text: str):
    found = URL_REGEX.findall(text or "")
    cleaned = []
    for u in found:
        u = u.rstrip(".,;:!?)")
        if u not in cleaned:
            cleaned.append(u)
    return cleaned


def analyze_url(url: str):
    signals = []
    score = 0
    cleaned_url = (url or "").strip()
    normalized = cleaned_url if cleaned_url.startswith(("http://", "https://")) else "http://" + cleaned_url
    try:
        parsed = urlparse(normalized)
        host = (parsed.hostname or "").lower()
        path = (parsed.path or "").lower()
    except ValueError:
        return 25, [("malformed_url", "URL format is invalid or disguised (often used in phishing).")]

    if host in URL_SHORTENERS:
        score += 20
        signals.append(("shortened_url", f"Shortened URL hides true destination ({host})."))

    if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", host):
        score += 25
        signals.append(("ip_url", f"URL uses a raw IP address ({host}) instead of a domain."))

    for tld in SUSPICIOUS_TLDS:
        if host.endswith(tld):
            score += 20
            signals.append(("suspicious_tld", f"Suspicious domain extension ({tld})."))
            break

    if "@" in normalized:
        score += 20
        signals.append(("obfuscated_url", "URL contains '@' symbol used to disguise real site."))

    if normalized.startswith("http://"):
        score += 8
        signals.append(("insecure_http", "Unencrypted HTTP link (missing HTTPS)."))

    phish_words = ["login", "verify", "kyc", "secure", "update", "bank", "signin", "wallet", "claim", "refund"]
    matched_words = [w for w in phish_words if w in host or w in path]
    if matched_words:
        score += min(18, len(matched_words) * 6)
        signals.append(("phishing_keywords", f"Link contains sensitive keywords: {', '.join(matched_words[:4])}."))

    return score, signals


def analyze_content(text: str, input_type: str = "text"):
    lowered = (text or "").lower()
    rule_score = 0
    signal_keys = []
    signal_details = []

    for key, weight, patterns in RULES:
        hits = [pat for pat in patterns if re.search(pat, lowered)]
        if hits:
            rule_score += weight
            signal_keys.append(key)
            signal_details.append(f"Detected pattern category: {key.replace('_', ' ').title()}")

    urls = extract_urls(text)
    if input_type == "url" and text and text.strip() not in urls:
        urls.insert(0, text.strip())

    for u in urls:
        u_score, u_signals = analyze_url(u)
        rule_score += u_score
        for k, detail in u_signals:
            if k not in signal_keys:
                signal_keys.append(k)
            signal_details.append(detail)

    if urls and ("banking_kyc" in signal_keys or "otp_request" in signal_keys or "urgency_threat" in signal_keys):
        rule_score += 12
        signal_details.append("Combines urgent/banking request with an external link.")

    ml_prob = get_ml_probability(text)
    if ml_prob is not None:
        ml_score = int(round(ml_prob * 100))
        signal_details.append(f"Trained ML Model scam probability: {ml_score}%")
        score = int(round(max(rule_score, (0.65 * rule_score) + (0.35 * ml_score))))
    else:
        score = rule_score

    score = max(0, min(100, score))

    if score >= 75:
        risk_level = "Critical Risk"
    elif score >= 50:
        risk_level = "High Risk"
    elif score >= 25:
        risk_level = "Medium Risk"
    else:
        risk_level = "Low Risk"

    return {
        "risk_score": score,
        "risk_level": risk_level,
        "signal_keys": signal_keys,
        "signal_details": signal_details,
        "urls": urls,
        "ml_probability": ml_prob,
    }
