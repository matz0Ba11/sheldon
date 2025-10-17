#!/usr/bin/env python3
"""
Sheldon.py — OSINT Dork Launcher (v1.0.0)
"""

import json
import os
import time
import webbrowser
from datetime import datetime

from sheldon.history import History
from sheldon import logger, utils
from sheldon.modes import basic, site_file, complex_site, global_file, global_complex
from styles.colors import print_preview, color

SHELDON_VERSION = "1.0.0"
SHELDON_HANDLE = "@yourhandle"
SETTINGS_PATH = "settings.json"
DEFAULT_SETTINGS = {"auto_launch_after_preview": True, "delay_seconds": 0.5}


def load_settings():
    if not os.path.exists(SETTINGS_PATH):
        with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_SETTINGS, f, indent=2)
        return dict(DEFAULT_SETTINGS)
    with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def open_entry_with_preview(entry, settings):
    """
    Always preview (print colored). If settings['auto_launch_after_preview'] is True,
    open the browser after preview and wait settings['delay_seconds'] between opens.
    """
    # ensure per-query log exists so preview shows log path
    log_path = logger.write_per_query_log(entry)
    entry["log_path"] = log_path

    # print preview (uses styles/colors.py highlighting)
    print_preview(entry)

    if settings.get("auto_launch_after_preview", True):
        try:
            webbrowser.open_new_tab(entry["url"])
            print(f"Opened -> {entry['url']}")
            print(f"Logged -> {log_path}")
        except Exception as e:
            print("Browser error:", e)
            print("URL:", entry["url"])
        delay = float(settings.get("delay_seconds", 0.0) or 0.0)
        if delay > 0:
            time.sleep(delay)
    else:
        print("Auto-launch disabled (use settings_manager.py to change settings).\n")

    return entry


def print_menu():
    print(
        """
=== Sheldon Main Menu ===
0) Show this menu again
1) Basic dork
2) Site file dork
3) Complex site dork
4) Global file dork
5) Global complex dork
h) View/manage history
s) Save session (JSON + CSV)
q) Quit
=========================
"""
    )


def print_history(history_obj):
    items = history_obj.list()
    if not items:
        print("History empty.\n")
        return
    print("\n=== Sheldon Session History ===")
    for i, e in enumerate(items, 1):
        ts = e.get("timestamp")
        ts_str = ts.strftime("%Y-%m-%d %H:%M:%S") if hasattr(ts, "strftime") else str(ts)
        site = e.get("site") or "global"
        print(
            f"[{i}] {e.get('mode')} | {site} | \"{e.get('combo')}\" | run: {e.get('query')}"
        )
        print(f"     time: {ts_str}  log: {e.get('log_path', '')}")
    print("===============================\n")


def interact_history(history_obj, settings):
    if len(history_obj) == 0:
        print("No history yet.")
        return
    while True:
        print_history(history_obj)
        raw = input("Select entry number (r=rerun, e=edit, p=print log, s=save session, 0=back): ").strip()
        if raw in ("0", ""):
            return
        parts = raw.split()
        try:
            idx = int(parts[0])
            if not (1 <= idx <= len(history_obj.list())):
                print("Out of range.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue
        entry = history_obj.get(idx - 1)
        action = parts[1] if len(parts) > 1 else input("Action (r/e/p/s): ").strip().lower()
        if action == "r":
            new_entry = dict(entry)
            new_entry.pop("log_path", None)
            new_entry["timestamp"] = datetime.now()
            open_entry_with_preview(new_entry, settings)
            history_obj.add(new_entry)
        elif action == "e":
            mode = entry["mode"]
            print(f"Editing [{mode}] - Site: {entry.get('site')} Combo: {entry.get('combo')}")
            if mode in ("site_file", "complex_site"):
                new_site = input(f"New site (blank keep '{entry.get('site')}'): ").strip() or entry["site"]
                new_combo = input(f"New combo (blank keep '{entry.get('combo')}'): ").strip() or entry["combo"]
                compose = site_file.compose_query if mode == "site_file" else complex_site.compose_query
                try:
                    q = compose(new_site, new_combo)
                except Exception as e:
                    print("Error composing query:", e)
                    continue
                new_entry = {
                    "mode": mode,
                    "site": new_site,
                    "combo": new_combo,
                    "query": q,
                    "url": utils.build_google_search_url(q),
                    "timestamp": datetime.now(),
                }
            else:
                new_combo = input(f"New combo (blank keep '{entry.get('combo')}'): ").strip() or entry["combo"]
                q = new_combo
                new_entry = {
                    "mode": mode,
                    "site": entry.get("site"),
                    "combo": new_combo,
                    "query": q,
                    "url": utils.build_google_search_url(q),
                    "timestamp": datetime.now(),
                }
            open_entry_with_preview(new_entry, settings)
            history_obj.add(new_entry)
        elif action == "p":
            lp = entry.get("log_path")
            if lp and os.path.exists(lp):
                print(open(lp, "r", encoding="utf-8").read())
            else:
                print("No log available for that entry.")
        elif action == "s":
            j, c = logger.write_session_files(history_obj.list())
            print(f"Saved session -> {j}, {c}")
        else:
            print("Unknown action.")


def main():
    # print banner and handle/version
    try:
        print(open("banner/sheldon_banner.txt", "r", encoding="utf-8").read())
    except Exception:
        pass
    print(color(f"{SHELDON_HANDLE}  •  v{SHELDON_VERSION}\n", "menu"))

    settings = load_settings()
    print(f"Settings: auto_launch={settings['auto_launch_after_preview']} delay={settings['delay_seconds']}\n")

    history = History()

    print_menu()

    while True:
        cmd = input("Select (0–5, h, s, q): ").strip().lower()
        if cmd == "q":
            if len(history) > 0:
                j, c = logger.write_session_files(history.list())
                print(f"Session saved -> {j}, {c}")
            print("Goodbye from Sheldon.")
            return
        if cmd == "0":
            print_menu()
            continue

        modes = {"1": basic, "2": site_file, "3": complex_site, "4": global_file, "5": global_complex}
        if cmd in modes:
            entries = modes[cmd].run_interactive()
            for e in entries:
                e.setdefault("timestamp", datetime.now())
                e = open_entry_with_preview(e, settings)
                history.add(e)
            continue
        if cmd == "h":
            interact_history(history, settings)
            continue
        if cmd == "s":
            if len(history) == 0:
                print("No session data to save yet.")
                continue
            j, c = logger.write_session_files(history.list())
            print(f"Session saved -> {j}, {c}")
            continue
        print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
