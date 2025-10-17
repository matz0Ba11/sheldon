import re
from urllib.parse import quote_plus

def sanitize_for_filename(s: str) -> str:
    if not s:
        return "x"
    s = re.sub(r"\s+", "-", s.strip())
    s = re.sub(r"[<>:\"/\\|?*']", "", s)
    s = re.sub(r"-{2,}", "-", s)
    return s or "x"

def extract_filetype_and_keyword(combo: str):
    combo = combo or ""
    combo_lower = combo.lower()
    m = re.search(r"filetype:([a-z0-9]+)", combo_lower)
    filetype = m.group(1) if m else "any"
    quoted = re.findall(r'"([^"]+)"', combo)
    if quoted:
        keyword = quoted[0]
    else:
        tokens = re.split(r"\s+", combo)
        candidate = None
        for t in tokens:
            if not t: continue
            if ":" in t: continue
            if t.upper() in {"AND","OR","NOT"}: continue
            candidate = re.sub(r'[^A-Za-z0-9\-_.]', '', t)
            if candidate: break
        keyword = candidate or "general"
    return filetype, keyword

def build_google_search_url(query: str) -> str:
    return f"https://www.google.com/search?q={quote_plus(query)}"
