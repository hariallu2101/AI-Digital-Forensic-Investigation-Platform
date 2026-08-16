from urllib.parse import urlparse

SUSPICIOUS_EXTENSIONS = {".exe", ".dll", ".scr", ".bat", ".cmd", ".ps1", ".vbs"}

def level(score):
    if score >= 70:
        return "HIGH"
    if score >= 40:
        return "MEDIUM"
    return "LOW"

def score_browser(result):
    score = 0
    reasons = []
    visits = result.get("visits", [])
    downloads = result.get("downloads", [])

    suspicious_terms = ("login", "verify", "password", "wallet", "crypto", "free-money")
    suspicious = 0

    for v in visits:
        text = f'{v.get("url","")} {v.get("title","")}'.lower()
        if any(term in text for term in suspicious_terms):
            suspicious += 1

    if suspicious:
        score += min(45, suspicious * 10)
        reasons.append(f"{suspicious} visit(s) matched investigation keyword indicators")

    if len(downloads) >= 10:
        score += 15
        reasons.append("High number of browser downloads")

    return {"score": min(score, 100), "severity": level(min(score, 100)), "reasons": reasons}

def score_network(result):
    score = 0
    reasons = []
    events = result.get("events", [])
    unique_dest = result.get("unique_destinations", 0)
    top_ports = result.get("top_ports", [])

    if len(events) >= 100:
        score += 20
        reasons.append("Large number of network events")

    if unique_dest >= 30:
        score += 20
        reasons.append("High number of unique destination IPs")

    uncommon_ports = [p for p, _ in top_ports if str(p) not in {"80", "443", "53", "22", "25"}]
    if uncommon_ports:
        score += 20
        reasons.append("Traffic observed on less-common destination ports")

    return {"score": min(score, 100), "severity": level(min(score, 100)), "reasons": reasons}

def score_file(filename, extension=None):
    ext = extension or ""
    score = 60 if ext.lower() in SUSPICIOUS_EXTENSIONS else 5
    return {
        "score": score,
        "severity": level(score),
        "reasons": ["Executable/script-like extension"] if score >= 60 else []
    }

def score_url(url):
    parsed = urlparse(url)
    score = 0
    reasons = []
    if parsed.scheme not in {"http", "https"}:
        score += 20
        reasons.append("Unusual URL scheme")
    if "@" in url:
        score += 20
        reasons.append("URL contains @")
    if len(url) > 180:
        score += 15
        reasons.append("Unusually long URL")
    return {"score": min(score, 100), "severity": level(min(score, 100)), "reasons": reasons}
