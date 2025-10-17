"""
styles/colors.py
Color utilities for Sheldon (uses colorama for cross-platform compatibility).
Provides:
 - COLOR_MAP: role -> ANSI color code (editable)
 - set_colors(mapping): update colors at runtime
 - color(text, role): wrap text with color codes
 - highlight_dork(query): colorize a dork/query string
 - print_preview(entry): pretty preview using colors and highlighter
"""
import re, os, json
try:
    import colorama; colorama.init(autoreset=True)
except Exception:
    colorama = None

RESET = "\033[0m"
ANSI = {
    "black":"\033[30m","red":"\033[31m","green":"\033[32m","yellow":"\033[33m","blue":"\033[34m","magenta":"\033[35m","cyan":"\033[36m","white":"\033[37m",
    "bright_black":"\033[90m","bright_red":"\033[91m","bright_green":"\033[92m","bright_yellow":"\033[93m","bright_blue":"\033[94m","bright_magenta":"\033[95m","bright_cyan":"\033[96m","bright_white":"\033[97m",
}
COLOR_MAP = {
    "prompt":"bright_cyan","main_text":"white","menu":"bright_white",
    "site":"bright_green","operator":"bright_magenta","keyword":"bright_yellow","filetype":"bright_blue","boolean":"bright_red",
}
SETTINGS_PATH = os.path.join(os.path.dirname(__file__), "colors_settings.json")

def _load_overrides():
    if os.path.exists(SETTINGS_PATH):
        try:
            with open(SETTINGS_PATH,"r",encoding="utf-8") as f: data=json.load(f)
            if isinstance(data,dict):
                for k,v in data.items():
                    if k in COLOR_MAP and v in ANSI: COLOR_MAP[k]=v
        except Exception: pass
_load_overrides()

def save_overrides(mapping: dict):
    filtered = {k:v for k,v in mapping.items() if k in COLOR_MAP and v in ANSI}
    if not filtered: return
    merged = dict(COLOR_MAP); merged.update(filtered)
    with open(SETTINGS_PATH,"w",encoding="utf-8") as f: json.dump(merged,f,indent=2)

def set_colors(mapping: dict):
    for k,v in mapping.items():
        if k in COLOR_MAP and v in ANSI: COLOR_MAP[k]=v

def color(text: str, role: str) -> str:
    c = COLOR_MAP.get(role)
    if not c or c not in ANSI: return text
    return f"{ANSI[c]}{text}{RESET}"

OPERATOR_PATTERN = re.compile(r"\b(site:|filetype:|inurl:|intitle:|intext:|ext:|allinurl:|allintitle:|before:|after:|cache:|related:|link:)\b", re.IGNORECASE)
BOOLEAN_PATTERN  = re.compile(r"\b(AND|OR|NOT)\b", re.IGNORECASE)
QUOTED_PATTERN   = re.compile(r'"([^"]+)"')
FILETYPE_PATTERN = re.compile(r"\bfiletype:([A-Za-z0-9]+)\b", re.IGNORECASE)
SITE_PATTERN     = re.compile(r"\bsite:([^\s]+)\b", re.IGNORECASE)

def highlight_dork(query: str) -> str:
    if not query: return ""
    s = query
    placeholders = {}
    def quote_repl(m):
        key = f"__Q{len(placeholders)}__"; placeholders[key] = color(m.group(0), "keyword"); return key
    s = QUOTED_PATTERN.sub(quote_repl, s)
    s = FILETYPE_PATTERN.sub(lambda m: f"{color('filetype:', 'operator')}{color(m.group(1), 'filetype')}", s)
    s = SITE_PATTERN.sub(lambda m: f"{color('site:', 'operator')}{color(m.group(1), 'site')}", s)
    s = OPERATOR_PATTERN.sub(lambda m: color(m.group(1), "operator"), s)
    s = BOOLEAN_PATTERN.sub(lambda m: color(m.group(1), "boolean"), s)
    for k,v in placeholders.items(): s = s.replace(k, v)
    return s

def print_preview(entry: dict):
    print(color("--- PREVIEW ---","prompt"))
    print(color("Mode: ","prompt")+color(str(entry.get("mode","")),"main_text"))
    print(color("Query: ","prompt")+highlight_dork(str(entry.get("query",""))))
    print(color("URL: ","prompt")+color(str(entry.get("url","")),"main_text"))
    print(color("Log: ","prompt")+color(str(entry.get("log_path","")),"main_text"))
    print(color("--- END PREVIEW ---","prompt"))
