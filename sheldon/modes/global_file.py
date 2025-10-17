from ..utils import build_google_search_url

def prompt_combos(multiline_hint=None):
    if multiline_hint:
        print(multiline_hint)
    combos = []
    print("Enter global file combos one per line. Leave blank line to finish.")
    while True:
        combo = input(" Combo (blank to finish): ").strip()
        if combo == "":
            break
        combos.append(combo)
    return combos

def run_interactive():
    combos = prompt_combos('Enter global file combos (e.g. filetype:pdf "confidential").')
    entries = []
    for c in combos:
        q = c.strip()
        if not q:
            continue
        entries.append({"mode": "global_file", "site": None, "combo": c, "query": q, "url": build_google_search_url(q)})
    return entries
