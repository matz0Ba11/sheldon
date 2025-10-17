from ..utils import build_google_search_url
import re

def prompt_site(default=None):
    s = input(f"Enter target domain (e.g. example.com) or full 'site:example.com' [{default or ''}]: ").strip()
    if not s:
        return default
    return s

def prompt_combos(multiline_hint=None):
    if multiline_hint:
        print(multiline_hint)
    combos = []
    print("Enter search operator combos one per line. Leave blank line to finish.")
    while True:
        combo = input(" Combo (blank to finish): ").strip()
        if combo == "":
            break
        combos.append(combo)
    return combos

def compose_query(site, combo):
    combo = combo.strip()
    if re.search(r"\bsite:", combo, re.IGNORECASE):
        return combo
    if not site:
        raise ValueError("site required")
    if site.lower().startswith("site:"):
        site_part = site
    else:
        site_part = f"site:{site}"
    return f"{site_part} {combo}"

def run_interactive(default_site=None):
    site = prompt_site(default_site)
    if not site:
        print("No site supplied.")
        return []
    combos = prompt_combos('Enter file dork combos (e.g. filetype:pdf "confidential").')
    entries = []
    for c in combos:
        try:
            q = compose_query(site, c)
        except ValueError:
            continue
        entries.append({"mode": "site_file", "site": site, "combo": c, "query": q, "url": build_google_search_url(q)})
    return entries
