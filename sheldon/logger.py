import os, json, csv
from datetime import datetime
from .utils import sanitize_for_filename, extract_filetype_and_keyword

LOG_DIR = "logs"
SESSION_JSON = "session_log.json"
SESSION_CSV = "session_log.csv"

def ensure_log_dir():
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR, exist_ok=True)

def write_per_query_log(entry: dict) -> str:
    ensure_log_dir()
    ts = entry.get("timestamp") or datetime.now()
    timestamp = ts.strftime("%H-%M_%d-%m-%Y")
    site_raw = entry.get("site") or "global"
    site_label = sanitize_for_filename(site_raw.replace("site:", "").replace(":", "").replace("/", ""))
    filetype, keyword = extract_filetype_and_keyword(entry.get("combo", "") or "")
    ft_s = sanitize_for_filename(filetype)
    kw_s = sanitize_for_filename(keyword)
    filename = f"{site_label}-{ft_s}-{kw_s}-{timestamp}.log"
    path = os.path.join(LOG_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"timestamp: {ts.isoformat()}\n")
        f.write(f"mode: {entry.get('mode')}\n")
        f.write(f"site: {entry.get('site')}\n")
        f.write(f"combo: {entry.get('combo')}\n")
        f.write(f"query: {entry.get('query')}\n")
        f.write(f"url: {entry.get('url')}\n")
    return path

def write_session_files(history_items):
    serializable = []
    for e in history_items:
        serializable.append({
            "timestamp": (e.get("timestamp").isoformat() if hasattr(e.get("timestamp"), "isoformat") else str(e.get("timestamp"))),
            "mode": e.get("mode"),
            "site": e.get("site"),
            "combo": e.get("combo"),
            "query": e.get("query"),
            "url": e.get("url"),
            "log_path": e.get("log_path", "")
        })
    with open(SESSION_JSON, "w", encoding="utf-8") as jf:
        json.dump(serializable, jf, indent=2)
    with open(SESSION_CSV, "w", encoding="utf-8", newline='') as cf:
        writer = csv.DictWriter(cf, fieldnames=["timestamp","mode","site","combo","query","url","log_path"])
        writer.writeheader()
        for row in serializable:
            writer.writerow(row)
    return SESSION_JSON, SESSION_CSV
