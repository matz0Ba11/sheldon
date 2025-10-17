from ..utils import build_google_search_url

def run_interactive(default_combo=None):
    prompt = "Enter full dork (e.g. filetype:pdf inurl:\"secrets\")"
    if default_combo:
        prompt += f" [{default_combo}]"
    prompt += ": "
    dork = input(prompt).strip()
    if not dork:
        dork = default_combo
    if not dork:
        print("No dork provided.")
        return []
    query = dork
    url = build_google_search_url(query)
    entry = {"mode": "basic", "site": None, "combo": dork, "query": query, "url": url}
    return [entry]
