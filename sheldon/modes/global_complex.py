from ..utils import build_google_search_url

def prompt_combos(multiline_hint=None):
    if multiline_hint:
        print(multiline_hint)
    combos = []
    print("Enter global complex combos (any operators). Leave blank line to finish.")
    while True:
        combo = input(" Combo (blank to finish): ").strip()
        if combo == "":
            break
        combos.append(combo)
    return combos

def run_interactive():
    combos = prompt_combos('Enter global complex combos (any operators).')
    entries = []
    for c in combos:
        q = c.strip()
        if not q:
            continue
        entries.append({"mode": "global_complex", "site": None, "combo": c, "query": q, "url": build_google_search_url(q)})
    return entries
